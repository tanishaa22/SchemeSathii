package com.schemesaathi.controller;

import com.schemesaathi.service.StatisticsService;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;

import java.util.Map;

/**
 * Controller displaying dynamic corpus and database statistics.
 */
@Controller
public class StatisticsController {

    private final StatisticsService statisticsService;

    public StatisticsController(StatisticsService statisticsService) {
        this.statisticsService = statisticsService;
    }

    @GetMapping("/statistics")
    public String statistics(Model model) {
        Map<String, Object> stats = statisticsService.getComprehensiveStatistics();
        model.addAllAttributes(stats);
        return "statistics";
    }
}
