package com.schemesaathi.dto;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonProperty;
import java.util.ArrayList;
import java.util.List;

/**
 * Maps the JSON response returned by the Python NLP search endpoint.
 */
@JsonIgnoreProperties(ignoreUnknown = true)
public class NlpSearchResponseDto {

    private String query;

    @JsonProperty("preprocessed_query")
    private String preprocessedQuery;

    @JsonProperty("top_k")
    private Integer topK;

    @JsonProperty("threshold_applied")
    private Double thresholdApplied;

    @JsonProperty("total_found")
    private Integer totalFound;

    private List<SchemeDto> results = new ArrayList<>();

    private String error;

    public NlpSearchResponseDto() {
    }

    public String getQuery() {
        return query;
    }

    public void setQuery(String query) {
        this.query = query;
    }

    public String getPreprocessedQuery() {
        return preprocessedQuery;
    }

    public void setPreprocessedQuery(String preprocessedQuery) {
        this.preprocessedQuery = preprocessedQuery;
    }

    public Integer getTopK() {
        return topK;
    }

    public void setTopK(Integer topK) {
        this.topK = topK;
    }

    public Double getThresholdApplied() {
        return thresholdApplied;
    }

    public void setThresholdApplied(Double thresholdApplied) {
        this.thresholdApplied = thresholdApplied;
    }

    public Integer getTotalFound() {
        return totalFound;
    }

    public void setTotalFound(Integer totalFound) {
        this.totalFound = totalFound;
    }

    public List<SchemeDto> getResults() {
        return results;
    }

    public void setResults(List<SchemeDto> results) {
        this.results = results != null ? results : new ArrayList<>();
    }

    public String getError() {
        return error;
    }

    public void setError(String error) {
        this.error = error;
    }
}
