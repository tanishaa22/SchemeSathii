package com.schemesaathi.controller;

import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.security.CustomUserDetails;
import com.schemesaathi.service.SchemeService;
import com.schemesaathi.service.StatisticsService;
import com.schemesaathi.service.UserService;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;

import java.util.List;

/**
 * Controller for the SchemeSaathi Home Landing Page.
 * Displays personalized recommendations when the user is logged in.
 */
@Controller
public class HomeController {

    private final SchemeService schemeService;
    private final StatisticsService statisticsService;
    private final UserService userService;

    public HomeController(SchemeService schemeService, 
                          StatisticsService statisticsService,
                          UserService userService) {
        this.schemeService = schemeService;
        this.statisticsService = statisticsService;
        this.userService = userService;
    }

    @GetMapping("/")
    public String home(@AuthenticationPrincipal CustomUserDetails userDetails, Model model) {
        long totalSchemes = schemeService.getTotalCount();
        List<String> categories = schemeService.getCategories();
        List<String> states = schemeService.getStates();

        // Sample queries for student demonstration and quick viva testing
        List<String> exampleQueries = List.of(
            "scholarship for college students tuition fee",
            "free healthcare and hospitalization insurance for poor families",
            "income support and credit loan for small landholding farmers",
            "housing subsidy to build a pucca house in urban area",
            "savings scheme for girl child education and marriage",
            "unemployed youth training stipend and self employment loans"
        );

        model.addAttribute("totalSchemes", totalSchemes);
        model.addAttribute("totalCategories", categories.size());
        model.addAttribute("totalStates", states.size());
        model.addAttribute("exampleQueries", exampleQueries);
        model.addAttribute("categories", categories);

        // If user is authenticated via Spring Security, inject personalized recommendations
        if (userDetails != null && userDetails.getUser() != null) {
            model.addAttribute("currentUser", userDetails.getUser());
            List<SchemeDto> personalizedSchemes = userService.getPersonalizedRecommendations(userDetails.getUser(), 4);
            model.addAttribute("personalizedSchemes", personalizedSchemes);
        }

        return "index";
    }
}
