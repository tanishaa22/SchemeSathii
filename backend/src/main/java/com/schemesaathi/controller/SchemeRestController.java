package com.schemesaathi.controller;

import com.schemesaathi.dto.NlpSearchResponseDto;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.dto.SearchRequestDto;
import com.schemesaathi.service.DatasetImportService;
import com.schemesaathi.service.SchemeService;
import com.schemesaathi.service.SearchService;
import com.schemesaathi.service.StatisticsService;
import jakarta.validation.Valid;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

/**
 * REST API Controller exposing SchemeSaathi operations for external clients.
 */
@RestController
@RequestMapping("/api")
public class SchemeRestController {

    private final SearchService searchService;
    private final SchemeService schemeService;
    private final StatisticsService statisticsService;
    private final DatasetImportService datasetImportService;

    public SchemeRestController(
            SearchService searchService,
            SchemeService schemeService,
            StatisticsService statisticsService,
            DatasetImportService datasetImportService) {
        this.searchService = searchService;
        this.schemeService = schemeService;
        this.statisticsService = statisticsService;
        this.datasetImportService = datasetImportService;
    }

    @PostMapping("/search")
    public ResponseEntity<NlpSearchResponseDto> searchSchemes(@Valid @RequestBody SearchRequestDto request) {
        NlpSearchResponseDto response = searchService.searchSchemes(request);
        return ResponseEntity.ok(response);
    }

    @GetMapping("/schemes")
    public ResponseEntity<Page<SchemeDto>> getSchemes(
            @RequestParam(name = "category", required = false) String category,
            @RequestParam(name = "state", required = false) String state,
            @RequestParam(name = "page", defaultValue = "0") int page,
            @RequestParam(name = "size", defaultValue = "10") int size) {
        Pageable pageable = PageRequest.of(page, size);
        Page<SchemeDto> schemes = schemeService.getSchemesFiltered(category, state, pageable);
        return ResponseEntity.ok(schemes);
    }

    @GetMapping("/schemes/{id}")
    public ResponseEntity<SchemeDto> getSchemeById(@PathVariable("id") Long id) {
        SchemeDto scheme = schemeService.getSchemeById(id);
        return ResponseEntity.ok(scheme);
    }

    @GetMapping("/stats")
    public ResponseEntity<Map<String, Object>> getStatistics() {
        return ResponseEntity.ok(statisticsService.getComprehensiveStatistics());
    }

    @PostMapping("/sync")
    public ResponseEntity<Map<String, Object>> syncDatabase() {
        int imported = datasetImportService.syncWithNlpCorpus();
        return ResponseEntity.ok(Map.of(
            "status", "SUCCESS",
            "message", "Database synchronization completed.",
            "records_imported", imported
        ));
    }
}
