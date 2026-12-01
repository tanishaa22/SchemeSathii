package com.schemesaathi.controller;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.schemesaathi.dto.NlpSearchResponseDto;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.dto.SearchRequestDto;
import com.schemesaathi.service.DatasetImportService;
import com.schemesaathi.service.SchemeService;
import com.schemesaathi.service.SearchService;
import com.schemesaathi.service.StatisticsService;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.Pageable;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;

import java.util.List;
import java.util.Map;

import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@ExtendWith(MockitoExtension.class)
class SchemeRestControllerTest {

    private MockMvc mockMvc;
    private ObjectMapper objectMapper;

    @Mock
    private SearchService searchService;

    @Mock
    private SchemeService schemeService;

    @Mock
    private StatisticsService statisticsService;

    @Mock
    private DatasetImportService datasetImportService;

    @InjectMocks
    private SchemeRestController schemeRestController;

    private SchemeDto testScheme;

    @BeforeEach
    void setUp() {
        objectMapper = new ObjectMapper();
        mockMvc = MockMvcBuilders.standaloneSetup(schemeRestController).build();

        testScheme = new SchemeDto();
        testScheme.setId(1L);
        testScheme.setSchemeName("PM-KISAN");
        testScheme.setDescription("Income support for farmers");
        testScheme.setCategory("Agriculture");
        testScheme.setState("All India (Central)");
    }

    @Test
    @DisplayName("POST /api/search should return search results JSON")
    void shouldReturnSearchResultsJson() throws Exception {
        SearchRequestDto request = new SearchRequestDto("financial aid", 5, 0.05);

        NlpSearchResponseDto mockResponse = new NlpSearchResponseDto();
        mockResponse.setQuery("financial aid");
        mockResponse.setTotalFound(1);
        mockResponse.setResults(List.of(testScheme));

        when(searchService.searchSchemes(any(SearchRequestDto.class))).thenReturn(mockResponse);

        mockMvc.perform(post("/api/search")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(request)))
                .andExpect(status().isOk())
                .andExpect(content().contentType(MediaType.APPLICATION_JSON))
                .andExpect(jsonPath("$.query").value("financial aid"))
                .andExpect(jsonPath("$.total_found").value(1))
                .andExpect(jsonPath("$.results[0].scheme_name").value("PM-KISAN"));
    }

    @Test
    @DisplayName("GET /api/schemes/{id} should return scheme JSON")
    void shouldReturnSchemeByIdJson() throws Exception {
        when(schemeService.getSchemeById(1L)).thenReturn(testScheme);

        mockMvc.perform(get("/api/schemes/1"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.id").value(1))
                .andExpect(jsonPath("$.scheme_name").value("PM-KISAN"));
    }

    @Test
    @DisplayName("GET /api/stats should return statistics JSON")
    void shouldReturnStatisticsJson() throws Exception {
        when(statisticsService.getComprehensiveStatistics()).thenReturn(Map.of(
            "database_schemes_count", 20L,
            "total_categories", 7
        ));

        mockMvc.perform(get("/api/stats"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.database_schemes_count").value(20))
                .andExpect(jsonPath("$.total_categories").value(7));
    }
}
