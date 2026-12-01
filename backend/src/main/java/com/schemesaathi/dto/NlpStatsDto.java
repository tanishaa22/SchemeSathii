package com.schemesaathi.dto;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonProperty;
import java.util.List;
import java.util.Map;

/**
 * Maps the JSON response returned by the Python NLP stats endpoint.
 */
@JsonIgnoreProperties(ignoreUnknown = true)
public class NlpStatsDto {

    @JsonProperty("total_schemes")
    private Long totalSchemes;

    @JsonProperty("is_real_kaggle_dataset")
    private Boolean isRealKaggleDataset;

    @JsonProperty("dataset_file")
    private String datasetFile;

    @JsonProperty("vocabulary_size")
    private Integer vocabularySize;

    @JsonProperty("total_categories")
    private Integer totalCategories;

    @JsonProperty("category_distribution")
    private Map<String, Long> categoryDistribution;

    @JsonProperty("total_states")
    private Integer totalStates;

    @JsonProperty("state_distribution")
    private Map<String, Long> stateDistribution;

    @JsonProperty("sample_vocabulary_terms")
    private List<String> sampleVocabularyTerms;

    public NlpStatsDto() {
    }

    public Long getTotalSchemes() {
        return totalSchemes;
    }

    public void setTotalSchemes(Long totalSchemes) {
        this.totalSchemes = totalSchemes;
    }

    public Boolean getIsRealKaggleDataset() {
        return isRealKaggleDataset;
    }

    public void setIsRealKaggleDataset(Boolean realKaggleDataset) {
        isRealKaggleDataset = realKaggleDataset;
    }

    public String getDatasetFile() {
        return datasetFile;
    }

    public void setDatasetFile(String datasetFile) {
        this.datasetFile = datasetFile;
    }

    public Integer getVocabularySize() {
        return vocabularySize;
    }

    public void setVocabularySize(Integer vocabularySize) {
        this.vocabularySize = vocabularySize;
    }

    public Integer getTotalCategories() {
        return totalCategories;
    }

    public void setTotalCategories(Integer totalCategories) {
        this.totalCategories = totalCategories;
    }

    public Map<String, Long> getCategoryDistribution() {
        return categoryDistribution;
    }

    public void setCategoryDistribution(Map<String, Long> categoryDistribution) {
        this.categoryDistribution = categoryDistribution;
    }

    public Integer getTotalStates() {
        return totalStates;
    }

    public void setTotalStates(Integer totalStates) {
        this.totalStates = totalStates;
    }

    public Map<String, Long> getStateDistribution() {
        return stateDistribution;
    }

    public void setStateDistribution(Map<String, Long> stateDistribution) {
        this.stateDistribution = stateDistribution;
    }

    public List<String> getSampleVocabularyTerms() {
        return sampleVocabularyTerms;
    }

    public void setSampleVocabularyTerms(List<String> sampleVocabularyTerms) {
        this.sampleVocabularyTerms = sampleVocabularyTerms;
    }
}
