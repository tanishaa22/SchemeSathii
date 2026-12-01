package com.schemesaathi.service;

import com.schemesaathi.client.NlpRestClient;
import com.schemesaathi.dto.NlpStatsDto;
import com.schemesaathi.repository.SchemeRepository;
import org.springframework.stereotype.Service;

import java.util.*;

/**
 * Service aggregating statistics from both MySQL database and Python NLP engine.
 */
@Service
public class StatisticsService {

    private final SchemeRepository schemeRepository;
    private final NlpRestClient nlpRestClient;

    public StatisticsService(SchemeRepository schemeRepository, NlpRestClient nlpRestClient) {
        this.schemeRepository = schemeRepository;
        this.nlpRestClient = nlpRestClient;
    }

    public Map<String, Object> getComprehensiveStatistics() {
        Map<String, Object> stats = new HashMap<>();

        // Database counts
        long dbSchemeCount = schemeRepository.count();
        stats.put("database_schemes_count", dbSchemeCount);

        List<Object[]> dbCategories = schemeRepository.countSchemesByCategory();
        Map<String, Long> categoryMap = new LinkedHashMap<>();
        for (Object[] row : dbCategories) {
            String cat = (String) row[0];
            Long count = (Long) row[1];
            if (cat != null && !cat.trim().isEmpty()) {
                categoryMap.put(cat, count);
            }
        }
        stats.put("category_distribution", categoryMap);
        stats.put("total_categories", categoryMap.size());

        List<Object[]> dbStates = schemeRepository.countSchemesByState();
        Map<String, Long> stateMap = new LinkedHashMap<>();
        for (Object[] row : dbStates) {
            String st = (String) row[0];
            Long count = (Long) row[1];
            if (st != null && !st.trim().isEmpty()) {
                stateMap.put(st, count);
            }
        }
        stats.put("state_distribution", stateMap);
        stats.put("total_states", stateMap.size());

        // NLP Microservice stats
        NlpStatsDto nlpStats = nlpRestClient.getCorpusStats();
        stats.put("nlp_vocabulary_size", nlpStats.getVocabularySize() != null ? nlpStats.getVocabularySize() : 0);
        stats.put("is_real_kaggle_dataset", Boolean.TRUE.equals(nlpStats.getIsRealKaggleDataset()));
        stats.put("dataset_file", nlpStats.getDatasetFile() != null ? nlpStats.getDatasetFile() : "None");
        stats.put("sample_vocabulary_terms", nlpStats.getSampleVocabularyTerms() != null ? nlpStats.getSampleVocabularyTerms() : Collections.emptyList());
        stats.put("nlp_service_healthy", nlpRestClient.isHealthy());

        return stats;
    }
}
