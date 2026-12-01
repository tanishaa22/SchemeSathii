package com.schemesaathi.service;

import com.schemesaathi.client.NlpRestClient;
import com.schemesaathi.dto.NlpSearchResponseDto;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.dto.SearchRequestDto;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.util.Collections;
import java.util.List;

/**
 * Service orchestrating NLP search queries between Spring Boot and the Python NLP engine.
 * 
 * Crucial Design Principle:
 * Natural language search is calculated entirely by the Python TF-IDF and Cosine Similarity
 * engine, not by hardcoded Java string comparisons or simple SQL LIKE queries.
 */
@Service
public class SearchService {

    private static final Logger log = LoggerFactory.getLogger(SearchService.class);

    private final NlpRestClient nlpRestClient;
    private final Double defaultThreshold;

    public SearchService(
            NlpRestClient nlpRestClient,
            @Value("${nlp.similarity.threshold:0.05}") Double defaultThreshold) {
        this.nlpRestClient = nlpRestClient;
        this.defaultThreshold = defaultThreshold;
    }

    public NlpSearchResponseDto searchSchemes(SearchRequestDto requestDto) {
        if (requestDto == null || requestDto.getQuery() == null || requestDto.getQuery().trim().isEmpty()) {
            NlpSearchResponseDto emptyResponse = new NlpSearchResponseDto();
            emptyResponse.setQuery("");
            emptyResponse.setTotalFound(0);
            emptyResponse.setResults(Collections.emptyList());
            return emptyResponse;
        }

        int topK = requestDto.getTopK() != null ? requestDto.getTopK() : 5;
        Double threshold = requestDto.getThreshold() != null ? requestDto.getThreshold() : defaultThreshold;

        log.info("Executing NLP natural language search for query: '{}' (topK={}, threshold={})", 
                requestDto.getQuery(), topK, threshold);

        return nlpRestClient.search(requestDto.getQuery().trim(), topK, threshold);
    }
}
