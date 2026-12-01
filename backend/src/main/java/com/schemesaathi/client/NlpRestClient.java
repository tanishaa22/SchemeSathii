package com.schemesaathi.client;

import com.schemesaathi.dto.NlpSearchResponseDto;
import com.schemesaathi.dto.NlpStatsDto;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.exception.NlpServiceException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.web.client.RestTemplateBuilder;
import org.springframework.core.ParameterizedTypeReference;
import org.springframework.http.*;
import org.springframework.stereotype.Component;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.RestClientResponseException;
import org.springframework.web.client.RestTemplate;

import java.time.Duration;
import java.util.*;

/**
 * Dedicated HTTP REST Client communicating with the Python Flask NLP Microservice.
 * 
 * Uses Spring's RestTemplate with strict timeouts and resilient error handling.
 */
@Component
public class NlpRestClient {

    private static final Logger log = LoggerFactory.getLogger(NlpRestClient.class);

    private final RestTemplate restTemplate;
    private final String nlpServiceUrl;

    public NlpRestClient(
            RestTemplateBuilder builder,
            @Value("${nlp.service.url:http://localhost:5000}") String nlpServiceUrl,
            @Value("${nlp.client.connect-timeout-ms:5000}") int connectTimeout,
            @Value("${nlp.client.read-timeout-ms:10000}") int readTimeout) {
        this.nlpServiceUrl = nlpServiceUrl.endsWith("/") ? nlpServiceUrl.substring(0, nlpServiceUrl.length() - 1) : nlpServiceUrl;
        this.restTemplate = builder
                .setConnectTimeout(Duration.ofMillis(connectTimeout))
                .setReadTimeout(Duration.ofMillis(readTimeout))
                .build();
    }

    /**
     * Calls Python Flask POST /api/nlp/search to perform TF-IDF and Cosine Similarity search.
     */
    public NlpSearchResponseDto search(String query, int topK, Double threshold) {
        String endpoint = nlpServiceUrl + "/api/nlp/search";
        Map<String, Object> requestPayload = new HashMap<>();
        requestPayload.put("query", query);
        requestPayload.put("topK", topK);
        if (threshold != null) {
            requestPayload.put("threshold", threshold);
        }

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        HttpEntity<Map<String, Object>> entity = new HttpEntity<>(requestPayload, headers);

        try {
            log.info("Dispatching NLP search query to Flask service: '{}' (topK={})", query, topK);
            ResponseEntity<NlpSearchResponseDto> response = restTemplate.postForEntity(
                    endpoint,
                    entity,
                    NlpSearchResponseDto.class
            );
            return response.getBody();
        } catch (ResourceAccessException ex) {
            log.error("Unable to connect to Python NLP service at {}: {}", endpoint, ex.getMessage());
            throw new NlpServiceException(
                "Unable to connect to SchemeSaathi NLP Microservice at " + nlpServiceUrl + 
                ". Please ensure the Python Flask service is running (python app.py).", ex
            );
        } catch (RestClientResponseException ex) {
            log.error("NLP service returned HTTP error {}: {}", ex.getStatusCode(), ex.getResponseBodyAsString());
            throw new NlpServiceException("NLP search failed: " + ex.getResponseBodyAsString(), ex);
        } catch (Exception ex) {
            log.error("Unexpected error during NLP search call: {}", ex.getMessage(), ex);
            throw new NlpServiceException("Unexpected error communicating with NLP service.", ex);
        }
    }

    /**
     * Calls Python Flask GET /api/nlp/stats to fetch vocabulary and corpus stats.
     */
    public NlpStatsDto getCorpusStats() {
        String endpoint = nlpServiceUrl + "/api/nlp/stats";
        try {
            ResponseEntity<NlpStatsDto> response = restTemplate.getForEntity(endpoint, NlpStatsDto.class);
            return response.getBody();
        } catch (Exception ex) {
            log.warn("Could not retrieve stats from NLP service: {}. Returning empty stats.", ex.getMessage());
            return new NlpStatsDto();
        }
    }

    /**
     * Calls Python Flask GET /api/nlp/schemes to retrieve all canonical schemes for DB sync.
     */
    public List<SchemeDto> fetchAllSchemesFromNlpService() {
        String endpoint = nlpServiceUrl + "/api/nlp/schemes";
        try {
            log.info("Fetching schemes from Python NLP service for database import: {}", endpoint);
            ResponseEntity<Map<String, Object>> response = restTemplate.exchange(
                    endpoint,
                    HttpMethod.GET,
                    null,
                    new ParameterizedTypeReference<>() {}
            );

            Map<String, Object> body = response.getBody();
            if (body != null && body.containsKey("schemes")) {
                List<?> rawList = (List<?>) body.get("schemes");
                List<SchemeDto> schemeDtos = new ArrayList<>();
                for (Object item : rawList) {
                    if (item instanceof Map<?, ?> m) {
                        SchemeDto dto = new SchemeDto();
                        if (m.get("id") != null) {
                            dto.setId(((Number) m.get("id")).longValue());
                        }
                        dto.setSchemeName((String) m.get("scheme_name"));
                        dto.setDescription((String) m.get("description"));
                        dto.setBenefits((String) m.get("benefits"));
                        dto.setEligibilityCriteria((String) m.get("eligibility_criteria"));
                        dto.setCategory((String) m.get("category"));
                        dto.setBeneficiaryGroup((String) m.get("beneficiary_group"));
                        dto.setState((String) m.get("state"));
                        dto.setApplicationProcedure((String) m.get("application_procedure"));
                        dto.setOfficialWebsite((String) m.get("official_website"));
                        schemeDtos.add(dto);
                    }
                }
                return schemeDtos;
            }
        } catch (Exception ex) {
            log.warn("Unable to fetch schemes directly from Python NLP service: {}", ex.getMessage());
        }
        return Collections.emptyList();
    }

    /**
     * Checks if Python Flask NLP service is reachable and responsive.
     */
    public boolean isHealthy() {
        String endpoint = nlpServiceUrl + "/health";
        try {
            ResponseEntity<Map<String, Object>> response = restTemplate.exchange(
                    endpoint,
                    HttpMethod.GET,
                    null,
                    new ParameterizedTypeReference<>() {}
            );
            return response.getStatusCode() == HttpStatus.OK;
        } catch (Exception ex) {
            return false;
        }
    }

    public String getNlpServiceUrl() {
        return nlpServiceUrl;
    }
}
