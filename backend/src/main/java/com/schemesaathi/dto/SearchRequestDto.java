package com.schemesaathi.dto;

import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

/**
 * Data Transfer Object for user search requests.
 */
public class SearchRequestDto {

    @NotBlank(message = "Search query cannot be empty.")
    @Size(min = 2, max = 500, message = "Query length must be between 2 and 500 characters.")
    private String query;

    @Min(value = 1, message = "Results count must be at least 1.")
    @Max(value = 50, message = "Results count cannot exceed 50.")
    private Integer topK = 5;

    private Double threshold = 0.05;

    public SearchRequestDto() {
    }

    public SearchRequestDto(String query, Integer topK, Double threshold) {
        this.query = query;
        this.topK = topK != null ? topK : 5;
        this.threshold = threshold != null ? threshold : 0.05;
    }

    public String getQuery() {
        return query;
    }

    public void setQuery(String query) {
        this.query = query;
    }

    public Integer getTopK() {
        return topK;
    }

    public void setTopK(Integer topK) {
        this.topK = topK;
    }

    public Double getThreshold() {
        return threshold;
    }

    public void setThreshold(Double threshold) {
        this.threshold = threshold;
    }
}
