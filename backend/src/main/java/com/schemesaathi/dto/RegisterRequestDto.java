package com.schemesaathi.dto;

import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import java.util.ArrayList;
import java.util.List;

/**
 * Data Transfer Object capturing comprehensive registration details:
 * - Basic Account Security: Full Name, Email, Mobile, Password, Confirm Password
 * - Demographic & Personalization: State, District, Age Group, Occupation, Residence Type, Language, Categories
 */
public class RegisterRequestDto {

    @NotBlank(message = "Full Name is required")
    @Size(min = 2, max = 150, message = "Full Name must be between 2 and 150 characters")
    private String fullName;

    @NotBlank(message = "Email Address is required")
    @Email(message = "Please enter a valid email address")
    private String email;

    private String mobileNumber;

    @NotBlank(message = "Password is required")
    @Size(min = 6, max = 64, message = "Password must be at least 6 characters long")
    private String password;

    @NotBlank(message = "Please confirm your password")
    private String confirmPassword;

    private String state;
    private String district;
    private String ageGroup;
    private String occupation;
    private String residenceType; // Rural / Urban / Semi-Urban
    private String preferredLanguage;

    // Multi-select categories of interest
    private List<String> interestedCategories = new ArrayList<>();

    public RegisterRequestDto() {
    }

    public String getFullName() {
        return fullName;
    }

    public void setFullName(String fullName) {
        this.fullName = fullName;
    }

    public String getEmail() {
        return email;
    }

    public void setEmail(String email) {
        this.email = email;
    }

    public String getMobileNumber() {
        return mobileNumber;
    }

    public void setMobileNumber(String mobileNumber) {
        this.mobileNumber = mobileNumber;
    }

    public String getPassword() {
        return password;
    }

    public void setPassword(String password) {
        this.password = password;
    }

    public String getConfirmPassword() {
        return confirmPassword;
    }

    public void setConfirmPassword(String confirmPassword) {
        this.confirmPassword = confirmPassword;
    }

    public String getState() {
        return state;
    }

    public void setState(String state) {
        this.state = state;
    }

    public String getDistrict() {
        return district;
    }

    public void setDistrict(String district) {
        this.district = district;
    }

    public String getAgeGroup() {
        return ageGroup;
    }

    public void setAgeGroup(String ageGroup) {
        this.ageGroup = ageGroup;
    }

    public String getOccupation() {
        return occupation;
    }

    public void setOccupation(String occupation) {
        this.occupation = occupation;
    }

    public String getResidenceType() {
        return residenceType;
    }

    public void setResidenceType(String residenceType) {
        this.residenceType = residenceType;
    }

    public String getPreferredLanguage() {
        return preferredLanguage;
    }

    public void setPreferredLanguage(String preferredLanguage) {
        this.preferredLanguage = preferredLanguage;
    }

    public List<String> getInterestedCategories() {
        return interestedCategories;
    }

    public void setInterestedCategories(List<String> interestedCategories) {
        this.interestedCategories = interestedCategories;
    }
}
