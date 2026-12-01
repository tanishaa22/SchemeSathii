package com.schemesaathi.controller;

import com.schemesaathi.dto.NlpSearchResponseDto;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.dto.SearchRequestDto;
import com.schemesaathi.service.SchemeService;
import com.schemesaathi.service.SearchService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;

import java.util.List;

/**
 * Controller handling scheme browsing, NLP search results, and scheme details view.
 */
@Controller
@RequestMapping("/schemes")
public class SchemeController {

    private static final Logger log = LoggerFactory.getLogger(SchemeController.class);

    private final SchemeService schemeService;
    private final SearchService searchService;

    public SchemeController(SchemeService schemeService, SearchService searchService) {
        this.schemeService = schemeService;
        this.searchService = searchService;
    }

    /**
     * Browses schemes with pagination, category filter, and state filter.
     */
    @GetMapping
    public String browseSchemes(
            @RequestParam(name = "category", required = false) String category,
            @RequestParam(name = "state", required = false) String state,
            @RequestParam(name = "page", defaultValue = "0") int page,
            @RequestParam(name = "size", defaultValue = "10") int size,
            Model model) {

        int pageNum = Math.max(0, page);
        int pageSize = Math.min(50, Math.max(1, size));
        Pageable pageable = PageRequest.of(pageNum, pageSize, Sort.by("id").ascending());

        Page<SchemeDto> schemePage = schemeService.getSchemesFiltered(category, state, pageable);
        List<String> categories = schemeService.getCategories();
        List<String> states = schemeService.getStates();

        model.addAttribute("schemePage", schemePage);
        model.addAttribute("schemes", schemePage.getContent());
        model.addAttribute("currentPage", pageNum);
        model.addAttribute("totalPages", schemePage.getTotalPages());
        model.addAttribute("totalElements", schemePage.getTotalElements());
        model.addAttribute("selectedCategory", category != null ? category : "All");
        model.addAttribute("selectedState", state != null ? state : "All");
        model.addAttribute("categories", categories);
        model.addAttribute("states", states);

        return "browse-schemes";
    }

    /**
     * Executes Natural Language Search using Python TF-IDF and Cosine Similarity engine.
     */
    @GetMapping("/search")
    public String searchSchemes(
            @RequestParam(name = "q", required = false) String query,
            @RequestParam(name = "topK", defaultValue = "5") int topK,
            @RequestParam(name = "threshold", defaultValue = "0.05") double threshold,
            Model model) {

        if (query == null || query.trim().isEmpty()) {
            model.addAttribute("query", "");
            model.addAttribute("results", List.of());
            model.addAttribute("totalFound", 0);
            model.addAttribute("emptyQuery", true);
            return "search-results";
        }

        String cleanQuery = query.trim();
        SearchRequestDto requestDto = new SearchRequestDto(cleanQuery, topK, threshold);
        NlpSearchResponseDto searchResponse = searchService.searchSchemes(requestDto);

        model.addAttribute("query", cleanQuery);
        model.addAttribute("preprocessedQuery", searchResponse.getPreprocessedQuery());
        model.addAttribute("results", searchResponse.getResults());
        model.addAttribute("totalFound", searchResponse.getTotalFound());
        model.addAttribute("topK", topK);
        model.addAttribute("threshold", threshold);
        model.addAttribute("emptyQuery", false);

        return "search-results";
    }

    /**
     * Displays complete scheme details.
     */
    @GetMapping("/{id}")
    public String viewSchemeDetails(@PathVariable("id") Long id, Model model) {
        SchemeDto scheme = schemeService.getSchemeById(id);
        model.addAttribute("scheme", scheme);
        return "scheme-details";
    }
}
