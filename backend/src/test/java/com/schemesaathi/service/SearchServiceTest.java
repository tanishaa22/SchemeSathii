package com.schemesaathi.service;

import com.schemesaathi.client.NlpRestClient;
import com.schemesaathi.dto.NlpSearchResponseDto;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.dto.SearchRequestDto;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.util.List;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class SearchServiceTest {

    @Mock
    private NlpRestClient nlpRestClient;

    private SearchService searchService;

    @BeforeEach
    void setUp() {
        searchService = new SearchService(nlpRestClient, 0.05);
    }

    @Test
    @DisplayName("Should delegate valid query to NlpRestClient")
    void shouldDelegateValidQueryToRestClient() {
        SearchRequestDto request = new SearchRequestDto("scholarship for students", 5, 0.05);

        SchemeDto mockScheme = new SchemeDto();
        mockScheme.setId(1L);
        mockScheme.setSchemeName("Scholarship Scheme");
        mockScheme.setSimilarityScore(0.35);

        NlpSearchResponseDto mockResponse = new NlpSearchResponseDto();
        mockResponse.setQuery("scholarship for students");
        mockResponse.setTotalFound(1);
        mockResponse.setResults(List.of(mockScheme));

        when(nlpRestClient.search("scholarship for students", 5, 0.05)).thenReturn(mockResponse);

        NlpSearchResponseDto result = searchService.searchSchemes(request);

        assertNotNull(result);
        assertEquals(1, result.getTotalFound());
        assertEquals("Scholarship Scheme", result.getResults().get(0).getSchemeName());
        verify(nlpRestClient, times(1)).search("scholarship for students", 5, 0.05);
    }

    @Test
    @DisplayName("Should handle empty query without calling NlpRestClient")
    void shouldHandleEmptyQuerySafely() {
        SearchRequestDto request = new SearchRequestDto("   ", 5, 0.05);

        NlpSearchResponseDto result = searchService.searchSchemes(request);

        assertNotNull(result);
        assertEquals(0, result.getTotalFound());
        assertTrue(result.getResults().isEmpty());
        verify(nlpRestClient, never()).search(anyString(), anyInt(), anyDouble());
    }

    @Test
    @DisplayName("Should handle null request object safely")
    void shouldHandleNullRequestSafely() {
        NlpSearchResponseDto result = searchService.searchSchemes(null);

        assertNotNull(result);
        assertEquals(0, result.getTotalFound());
        assertTrue(result.getResults().isEmpty());
    }
}
