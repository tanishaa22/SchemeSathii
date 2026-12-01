package com.schemesaathi.client;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.schemesaathi.dto.NlpSearchResponseDto;
import com.schemesaathi.dto.NlpStatsDto;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.exception.NlpServiceException;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.boot.web.client.RestTemplateBuilder;
import org.springframework.http.HttpMethod;
import org.springframework.http.HttpStatus;
import org.springframework.http.MediaType;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.web.client.RestTemplate;

import java.lang.reflect.Field;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.*;
import static org.springframework.test.web.client.response.MockRestResponseCreators.*;

class NlpRestClientTest {

    private NlpRestClient nlpRestClient;
    private MockRestServiceServer mockServer;
    private ObjectMapper objectMapper;

    @BeforeEach
    void setUp() throws Exception {
        objectMapper = new ObjectMapper();
        RestTemplateBuilder builder = new RestTemplateBuilder();
        nlpRestClient = new NlpRestClient(builder, "http://localhost:5000", 2000, 2000);

        // Access internal RestTemplate via reflection for MockRestServiceServer binding
        Field restTemplateField = NlpRestClient.class.getDeclaredField("restTemplate");
        restTemplateField.setAccessible(true);
        RestTemplate restTemplate = (RestTemplate) restTemplateField.get(nlpRestClient);

        mockServer = MockRestServiceServer.createServer(restTemplate);
    }

    @Test
    @DisplayName("Should successfully send search request and parse response")
    void shouldSendSearchRequestAndParseResponse() throws Exception {
        NlpSearchResponseDto expectedResponse = new NlpSearchResponseDto();
        expectedResponse.setQuery("scholarship");
        expectedResponse.setTotalFound(1);

        SchemeDto scheme = new SchemeDto();
        scheme.setId(1L);
        scheme.setSchemeName("Scholarship Test");
        scheme.setSimilarityScore(0.28);
        expectedResponse.setResults(List.of(scheme));

        mockServer.expect(requestTo("http://localhost:5000/api/nlp/search"))
                .andExpect(method(HttpMethod.POST))
                .andExpect(content().contentType(MediaType.APPLICATION_JSON))
                .andRespond(withSuccess(objectMapper.writeValueAsString(expectedResponse), MediaType.APPLICATION_JSON));

        NlpSearchResponseDto response = nlpRestClient.search("scholarship", 5, 0.05);

        assertNotNull(response);
        assertEquals("scholarship", response.getQuery());
        assertEquals(1, response.getTotalFound());
        assertEquals(0.28, response.getResults().get(0).getSimilarityScore());
        mockServer.verify();
    }

    @Test
    @DisplayName("Should throw NlpServiceException on 500 error from NLP service")
    void shouldThrowNlpServiceExceptionOnError() {
        mockServer.expect(requestTo("http://localhost:5000/api/nlp/search"))
                .andExpect(method(HttpMethod.POST))
                .andRespond(withServerError().body("{\"error\":\"Internal NLP failure\"}"));

        assertThrows(NlpServiceException.class, () -> nlpRestClient.search("crop loan", 5, 0.05));
        mockServer.verify();
    }

    @Test
    @DisplayName("Should fetch corpus stats")
    void shouldFetchCorpusStats() throws Exception {
        NlpStatsDto mockStats = new NlpStatsDto();
        mockStats.setTotalSchemes(20L);
        mockStats.setVocabularySize(350);

        mockServer.expect(requestTo("http://localhost:5000/api/nlp/stats"))
                .andExpect(method(HttpMethod.GET))
                .andRespond(withSuccess(objectMapper.writeValueAsString(mockStats), MediaType.APPLICATION_JSON));

        NlpStatsDto stats = nlpRestClient.getCorpusStats();

        assertNotNull(stats);
        assertEquals(20L, stats.getTotalSchemes());
        assertEquals(350, stats.getVocabularySize());
        mockServer.verify();
    }
}
