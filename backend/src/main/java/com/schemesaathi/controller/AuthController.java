package com.schemesaathi.controller;

import com.schemesaathi.dto.RegisterRequestDto;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.entity.User;
import com.schemesaathi.security.CustomUserDetails;
import com.schemesaathi.service.UserService;
import jakarta.validation.Valid;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.validation.BindingResult;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;

import java.util.Arrays;
import java.util.List;

@Controller
public class AuthController {

    private static final Logger log = LoggerFactory.getLogger(AuthController.class);

    private final UserService userService;

    public AuthController(UserService userService) {
        this.userService = userService;
    }

    // Reference options for registration dropdowns
    private final List<String> STATES = Arrays.asList(
            "All India (Central)", "Andhra Pradesh", "Assam", "Bihar", "Delhi", "Gujarat",
            "Haryana", "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra", "Odisha",
            "Punjab", "Rajasthan", "Tamil Nadu", "Telangana", "Uttar Pradesh", "West Bengal"
    );

    private final List<String> AGE_GROUPS = Arrays.asList(
            "Below 18 (Minor / School Student)",
            "18-25 (Youth / College Student)",
            "26-40 (Working Adult)",
            "41-59 (Middle Age)",
            "60+ (Senior Citizen)"
    );

    private final List<String> OCCUPATIONS = Arrays.asList(
            "Student",
            "Farmer / Cultivator",
            "Job Seeker / Unemployed Youth",
            "Business Owner / Micro-Entrepreneur",
            "Unorganized / Daily Wage Labourer",
            "Artisan / Craftsperson",
            "Salaried Employee",
            "Homemaker",
            "Other"
    );

    private final List<String> RESIDENCE_TYPES = Arrays.asList("Rural", "Urban", "Semi-Urban");

    private final List<String> LANGUAGES = Arrays.asList(
            "English", "Hindi", "Bengali", "Telugu", "Tamil", "Marathi", "Gujarati", "Kannada", "Odia", "Punjabi"
    );

    private final List<String> CATEGORIES = Arrays.asList(
            "Agriculture, Farming & Rural",
            "Health & Wellness",
            "Education & Learning",
            "Housing & Shelter",
            "Women & Child Welfare",
            "Social Welfare & Pensions",
            "Employment, Skills & Livelihood",
            "Banking, Financial Services & MSME",
            "Sanitation, Clean Energy & Environment"
    );

    @GetMapping("/login")
    public String showLoginPage(@RequestParam(value = "error", required = false) String error,
                                @RequestParam(value = "logout", required = false) String logout,
                                @RequestParam(value = "registered", required = false) String registered,
                                Model model) {
        if (error != null) {
            model.addAttribute("errorMessage", "Invalid Email/Mobile Number or Password. Please try again.");
        }
        if (logout != null) {
            model.addAttribute("successMessage", "You have been logged out successfully.");
        }
        if (registered != null) {
            model.addAttribute("successMessage", "Account created successfully! You can now log in with your credentials.");
        }
        return "login";
    }

    @GetMapping("/register")
    public String showRegistrationForm(Model model) {
        if (!model.containsAttribute("registerRequest")) {
            model.addAttribute("registerRequest", new RegisterRequestDto());
        }
        populateFormOptions(model);
        return "register";
    }

    @PostMapping("/register")
    public String processRegistration(@Valid @ModelAttribute("registerRequest") RegisterRequestDto dto,
                                      BindingResult bindingResult,
                                      Model model) {
        if (bindingResult.hasErrors()) {
            populateFormOptions(model);
            return "register";
        }

        try {
            userService.registerUser(dto);
            return "redirect:/login?registered=true";
        } catch (IllegalArgumentException e) {
            log.warn("Registration rejected: {}", e.getMessage());
            model.addAttribute("errorMessage", e.getMessage());
            populateFormOptions(model);
            return "register";
        } catch (Exception e) {
            log.error("Unexpected error during registration", e);
            model.addAttribute("errorMessage", "An unexpected error occurred during account creation. Please try again.");
            populateFormOptions(model);
            return "register";
        }
    }

    @GetMapping("/profile")
    public String showUserProfile(@AuthenticationPrincipal CustomUserDetails userDetails, Model model) {
        if (userDetails == null) {
            return "redirect:/login";
        }

        User user = userDetails.getUser();
        model.addAttribute("user", user);

        // Fetch personalized scheme recommendations for this user profile
        List<SchemeDto> recommendations = userService.getPersonalizedRecommendations(user, 6);
        model.addAttribute("recommendations", recommendations);

        return "profile";
    }

    private void populateFormOptions(Model model) {
        model.addAttribute("statesList", STATES);
        model.addAttribute("ageGroupsList", AGE_GROUPS);
        model.addAttribute("occupationsList", OCCUPATIONS);
        model.addAttribute("residenceTypesList", RESIDENCE_TYPES);
        model.addAttribute("languagesList", LANGUAGES);
        model.addAttribute("categoriesList", CATEGORIES);
    }
}
