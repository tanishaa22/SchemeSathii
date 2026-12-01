package com.schemesaathi.service;

import com.schemesaathi.client.NlpRestClient;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.entity.Scheme;
import com.schemesaathi.repository.SchemeRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.context.event.ApplicationReadyEvent;
import org.springframework.context.event.EventListener;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;

/**
 * Service responsible for synchronizing government welfare scheme records
 * between the Python NLP dataset and the MySQL database.
 * 
 * Ensures the MySQL database and NLP index are generated from the exact same
 * normalized dataset version.
 */
@Service
public class DatasetImportService {

    private static final Logger log = LoggerFactory.getLogger(DatasetImportService.class);

    private final SchemeRepository schemeRepository;
    private final NlpRestClient nlpRestClient;
    private final boolean autoSync;

    public DatasetImportService(
            SchemeRepository schemeRepository,
            NlpRestClient nlpRestClient,
            @Value("${scheme.import.auto-sync:true}") boolean autoSync) {
        this.schemeRepository = schemeRepository;
        this.nlpRestClient = nlpRestClient;
        this.autoSync = autoSync;
    }

    @EventListener(ApplicationReadyEvent.class)
    public void onApplicationReady() {
        if (!autoSync) {
            log.info("Automatic scheme dataset synchronization is disabled by configuration.");
            return;
        }

        long existingCount = schemeRepository.count();
        log.info("SchemeSaathi startup check: {} schemes currently stored in MySQL database.", existingCount);

        if (existingCount == 0) {
            log.info("MySQL database contains 0 scheme records. Initiating dataset synchronization...");
            syncWithNlpCorpus();
        } else {
            log.info("MySQL database is already populated with {} schemes.", existingCount);
        }
    }

    @Transactional
    public int syncWithNlpCorpus() {
        log.info("Attempting to synchronize schemes from Python NLP service...");
        List<SchemeDto> remoteSchemes = nlpRestClient.fetchAllSchemesFromNlpService();

        if (remoteSchemes != null && !remoteSchemes.isEmpty()) {
            log.info("Received {} scheme records from Python NLP service. Persisting to MySQL...", remoteSchemes.size());
            List<Scheme> entities = new ArrayList<>();
            for (SchemeDto dto : remoteSchemes) {
                entities.add(dto.toEntity());
            }
            schemeRepository.saveAll(entities);
            log.info("Successfully imported {} schemes into MySQL.", entities.size());
            return entities.size();
        }

        // Fallback: Read directly from CSV file if Python service is not yet started
        log.info("Python NLP service unreachable. Checking local canonical CSV file...");
        return importFromLocalCsvFile();
    }

    @Transactional
    public int importFromLocalCsvFile() {
        // Look for schemes.csv in nlp-service/data or relative paths
        File candidate = new File("../nlp-service/data/schemes.csv");
        if (!candidate.exists()) {
            candidate = new File("nlp-service/data/schemes.csv");
        }
        if (!candidate.exists()) {
            candidate = new File("data/schemes.csv");
        }

        if (!candidate.exists() || !candidate.isFile()) {
            log.warn("Local schemes CSV file not found at {}. Database remains empty until populated.", candidate.getAbsolutePath());
            return 0;
        }

        try (BufferedReader reader = new BufferedReader(new FileReader(candidate, StandardCharsets.UTF_8))) {
            String headerLine = reader.readLine();
            if (headerLine == null) return 0;

            String line;
            List<Scheme> schemes = new ArrayList<>();
            while ((line = reader.readLine()) != null) {
                // Parse CSV line (simple comma split considering quotes or standard parsing)
                String[] parts = parseCsvLine(line);
                if (parts.length >= 2) {
                    Scheme s = new Scheme();
                    s.setSchemeName(parts.length > 1 ? parts[1] : "");
                    s.setDescription(parts.length > 2 ? parts[2] : "");
                    s.setBenefits(parts.length > 3 ? parts[3] : "");
                    s.setEligibilityCriteria(parts.length > 4 ? parts[4] : "");
                    s.setCategory(parts.length > 5 ? parts[5] : "Social Welfare");
                    s.setBeneficiaryGroup(parts.length > 6 ? parts[6] : "Citizens");
                    s.setState(parts.length > 7 ? parts[7] : "All India (Central)");
                    s.setApplicationProcedure(parts.length > 8 ? parts[8] : "");
                    s.setOfficialWebsite(parts.length > 9 ? parts[9] : "");
                    schemes.add(s);
                }
            }

            if (!schemes.isEmpty()) {
                schemeRepository.saveAll(schemes);
                log.info("Successfully imported {} schemes from local CSV file into MySQL.", schemes.size());
                return schemes.size();
            }
        } catch (Exception ex) {
            log.error("Error reading schemes from local CSV file: {}", ex.getMessage(), ex);
        }
        return 0;
    }

    private String[] parseCsvLine(String line) {
        List<String> tokens = new ArrayList<>();
        StringBuilder sb = new StringBuilder();
        boolean inQuotes = false;
        for (int i = 0; i < line.length(); i++) {
            char c = line.charAt(i);
            if (c == '"') {
                inQuotes = !inQuotes;
            } else if (c == ',' && !inQuotes) {
                tokens.add(sb.toString().trim());
                sb.setLength(0);
            } else {
                sb.append(c);
            }
        }
        tokens.add(sb.toString().trim());
        return tokens.toArray(new String[0]);
    }
}
