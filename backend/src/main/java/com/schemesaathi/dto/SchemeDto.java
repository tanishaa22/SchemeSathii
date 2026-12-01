package com.schemesaathi.dto;

import com.fasterxml.jackson.annotation.JsonInclude;
import com.fasterxml.jackson.annotation.JsonProperty;
import com.schemesaathi.entity.Scheme;

/**
 * Data Transfer Object representing a scheme and its search relevance score.
 */
@JsonInclude(JsonInclude.Include.NON_NULL)
public class SchemeDto {

    private Long id;

    @JsonProperty("scheme_name")
    private String schemeName;

    private String description;
    private String benefits;

    @JsonProperty("eligibility_criteria")
    private String eligibilityCriteria;

    private String category;

    @JsonProperty("beneficiary_group")
    private String beneficiaryGroup;

    private String state;

    @JsonProperty("application_procedure")
    private String applicationProcedure;

    @JsonProperty("official_website")
    private String officialWebsite;

    @JsonProperty("similarity_score")
    private Double similarityScore;

    public SchemeDto() {
    }

    public static SchemeDto fromEntity(Scheme entity) {
        if (entity == null) return null;
        SchemeDto dto = new SchemeDto();
        dto.setId(entity.getId());
        dto.setSchemeName(entity.getSchemeName());
        dto.setDescription(entity.getDescription());
        dto.setBenefits(entity.getBenefits());
        dto.setEligibilityCriteria(entity.getEligibilityCriteria());
        dto.setCategory(entity.getCategory());
        dto.setBeneficiaryGroup(entity.getBeneficiaryGroup());
        dto.setState(entity.getState());
        dto.setApplicationProcedure(entity.getApplicationProcedure());
        dto.setOfficialWebsite(entity.getOfficialWebsite());
        return dto;
    }

    public Scheme toEntity() {
        Scheme scheme = new Scheme();
        scheme.setId(this.id);
        scheme.setSchemeName(this.schemeName);
        scheme.setDescription(this.description);
        scheme.setBenefits(this.benefits);
        scheme.setEligibilityCriteria(this.eligibilityCriteria);
        scheme.setCategory(this.category);
        scheme.setBeneficiaryGroup(this.beneficiaryGroup);
        scheme.setState(this.state);
        scheme.setApplicationProcedure(this.applicationProcedure);
        scheme.setOfficialWebsite(this.officialWebsite);
        return scheme;
    }

    // Getters and Setters

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getSchemeName() {
        return schemeName;
    }

    public void setSchemeName(String schemeName) {
        this.schemeName = schemeName;
    }

    public String getDescription() {
        return description;
    }

    public void setDescription(String description) {
        this.description = description;
    }

    public String getBenefits() {
        return benefits;
    }

    public void setBenefits(String benefits) {
        this.benefits = benefits;
    }

    public String getEligibilityCriteria() {
        return eligibilityCriteria;
    }

    public void setEligibilityCriteria(String eligibilityCriteria) {
        this.eligibilityCriteria = eligibilityCriteria;
    }

    public String getCategory() {
        return category;
    }

    public void setCategory(String category) {
        this.category = category;
    }

    public String getBeneficiaryGroup() {
        return beneficiaryGroup;
    }

    public void setBeneficiaryGroup(String beneficiaryGroup) {
        this.beneficiaryGroup = beneficiaryGroup;
    }

    public String getState() {
        return state;
    }

    public void setState(String state) {
        this.state = state;
    }

    public String getApplicationProcedure() {
        return applicationProcedure;
    }

    public void setApplicationProcedure(String applicationProcedure) {
        this.applicationProcedure = applicationProcedure;
    }

    public String getOfficialWebsite() {
        return officialWebsite;
    }

    public void setOfficialWebsite(String officialWebsite) {
        this.officialWebsite = officialWebsite;
    }

    public Double getSimilarityScore() {
        return similarityScore;
    }

    public void setSimilarityScore(Double similarityScore) {
        this.similarityScore = similarityScore;
    }
}
