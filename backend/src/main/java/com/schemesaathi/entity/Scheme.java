package com.schemesaathi.entity;

import jakarta.persistence.*;
import java.time.LocalDateTime;

/**
 * JPA Entity representing an Indian Government Welfare Scheme in MySQL.
 * 
 * Maps directly to the canonical schema shared between the Python NLP
 * indexing pipeline and the Spring Boot database.
 */
@Entity
@Table(
    name = "schemes",
    indexes = {
        @Index(name = "idx_scheme_category", columnList = "category"),
        @Index(name = "idx_scheme_state", columnList = "state"),
        @Index(name = "idx_scheme_name", columnList = "scheme_name")
    }
)
public class Scheme {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "scheme_name", nullable = false, length = 500)
    private String schemeName;

    @Column(name = "description", columnDefinition = "TEXT")
    private String description;

    @Column(name = "benefits", columnDefinition = "TEXT")
    private String benefits;

    @Column(name = "eligibility_criteria", columnDefinition = "TEXT")
    private String eligibilityCriteria;

    @Column(name = "category", length = 200)
    private String category;

    @Column(name = "beneficiary_group", length = 300)
    private String beneficiaryGroup;

    @Column(name = "state", length = 150)
    private String state;

    @Column(name = "application_procedure", columnDefinition = "TEXT")
    private String applicationProcedure;

    @Column(name = "official_website", length = 500)
    private String officialWebsite;

    @Column(name = "created_at", updatable = false)
    private LocalDateTime createdAt;

    @Column(name = "updated_at")
    private LocalDateTime updatedAt;

    public Scheme() {
    }

    public Scheme(Long id, String schemeName, String description, String benefits,
                  String eligibilityCriteria, String category, String beneficiaryGroup,
                  String state, String applicationProcedure, String officialWebsite) {
        this.id = id;
        this.schemeName = schemeName;
        this.description = description;
        this.benefits = benefits;
        this.eligibilityCriteria = eligibilityCriteria;
        this.category = category;
        this.beneficiaryGroup = beneficiaryGroup;
        this.state = state;
        this.applicationProcedure = applicationProcedure;
        this.officialWebsite = officialWebsite;
    }

    @PrePersist
    protected void onCreate() {
        this.createdAt = LocalDateTime.now();
        this.updatedAt = LocalDateTime.now();
    }

    @PreUpdate
    protected void onUpdate() {
        this.updatedAt = LocalDateTime.now();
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

    public LocalDateTime getCreatedAt() {
        return createdAt;
    }

    public void setCreatedAt(LocalDateTime createdAt) {
        this.createdAt = createdAt;
    }

    public LocalDateTime getUpdatedAt() {
        return updatedAt;
    }

    public void setUpdatedAt(LocalDateTime updatedAt) {
        this.updatedAt = updatedAt;
    }
}
