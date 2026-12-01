package com.schemesaathi.controller;

import com.schemesaathi.dto.NlpSearchResponseDto;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.dto.SearchRequestDto;
import com.schemesaathi.service.SchemeService;
import com.schemesaathi.service.SearchService;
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
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;

import java.util.List;

import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@ExtendWith(MockitoExtension.class)
class SchemeControllerTest {

    private MockMvc mockMvc;

    @Mock
    private SchemeService schemeService;

    @Mock
    private SearchService searchService;

    @InjectMocks
    private SchemeController schemeController;

    private SchemeDto testScheme;

    @BeforeEach
    void setUp() {
        mockMvc = MockMvcBuilders.standaloneSetup(schemeController).build();

        testScheme = new SchemeDto();
        testScheme.setId(1L);
        testScheme.setSchemeName("PM-KISAN");
        testScheme.setDescription("Income support for farmers");
        testScheme.setCategory("Agriculture");
        testScheme.setState("All India (Central)");
    }

    @Test
    @DisplayName("GET /schemes should render browse-schemes template")
    void shouldRenderBrowseSchemesPage() throws Exception {
        Page<SchemeDto> page = new PageImpl<>(List.of(testScheme));
        when(schemeService.getSchemesFiltered(any(), any(), any(Pageable.class))).thenReturn(page);
        when(schemeService.getCategories()).thenReturn(List.of("Agriculture"));
        when(schemeService.getStates()).thenReturn(List.of("All India (Central)"));

        mockMvc.perform(get("/schemes"))
                .andExpect(status().isOk())
                .andExpect(view().name("browse-schemes"))
                .andExpect(model().attributeExists("schemes"))
                .andExpect(model().attributeExists("categories"));
    }

    @Test
    @DisplayName("GET /schemes/search with query should call SearchService and render search-results template")
    void shouldRenderSearchResultsPage() throws Exception {
        NlpSearchResponseDto mockResponse = new NlpSearchResponseDto();
        mockResponse.setQuery("farmer income support");
        mockResponse.setTotalFound(1);
        mockResponse.setResults(List.of(testScheme));

        when(searchService.searchSchemes(any(SearchRequestDto.class))).thenReturn(mockResponse);

        mockMvc.perform(get("/schemes/search").param("q", "farmer income support"))
                .andExpect(status().isOk())
                .andExpect(view().name("search-results"))
                .andExpect(model().attributeExists("results"))
                .andExpect(model().attribute("totalFound", 1));
    }

    @Test
    @DisplayName("GET /schemes/{id} should render scheme-details template")
    void shouldRenderSchemeDetailsPage() throws Exception {
        when(schemeService.getSchemeById(1L)).thenReturn(testScheme);

        mockMvc.perform(get("/schemes/1"))
                .andExpect(status().isOk())
                .andExpect(view().name("scheme-details"))
                .andExpect(model().attributeExists("scheme"))
                .andExpect(model().attribute("scheme", testScheme));
    }
}
