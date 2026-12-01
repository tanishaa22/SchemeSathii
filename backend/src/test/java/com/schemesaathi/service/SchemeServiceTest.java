package com.schemesaathi.service;

import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.entity.Scheme;
import com.schemesaathi.exception.SchemeNotFoundException;
import com.schemesaathi.repository.SchemeRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;

import java.util.List;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class SchemeServiceTest {

    @Mock
    private SchemeRepository schemeRepository;

    @InjectMocks
    private SchemeService schemeService;

    private Scheme testScheme;

    @BeforeEach
    void setUp() {
        testScheme = new Scheme(
            1L,
            "Post-Matric Scholarship Scheme",
            "Financial aid for higher education",
            "Tuition fee waiver and maintenance allowance",
            "Annual family income below 2.5 lakh",
            "Education & Learning",
            "Students",
            "All India (Central)",
            "Apply via National Scholarship Portal",
            "https://scholarships.gov.in"
        );
    }

    @Test
    @DisplayName("Should find scheme by valid ID")
    void shouldFindSchemeByValidId() {
        when(schemeRepository.findById(1L)).thenReturn(Optional.of(testScheme));

        SchemeDto result = schemeService.getSchemeById(1L);

        assertNotNull(result);
        assertEquals(1L, result.getId());
        assertEquals("Post-Matric Scholarship Scheme", result.getSchemeName());
        verify(schemeRepository, times(1)).findById(1L);
    }

    @Test
    @DisplayName("Should throw SchemeNotFoundException for non-existent ID")
    void shouldThrowExceptionWhenSchemeNotFound() {
        when(schemeRepository.findById(999L)).thenReturn(Optional.empty());

        assertThrows(SchemeNotFoundException.class, () -> schemeService.getSchemeById(999L));
        verify(schemeRepository, times(1)).findById(999L);
    }

    @Test
    @DisplayName("Should return paginated schemes")
    void shouldReturnPaginatedSchemes() {
        Pageable pageable = PageRequest.of(0, 10);
        Page<Scheme> schemePage = new PageImpl<>(List.of(testScheme), pageable, 1);
        when(schemeRepository.findAll(pageable)).thenReturn(schemePage);

        Page<SchemeDto> result = schemeService.getAllSchemes(pageable);

        assertNotNull(result);
        assertEquals(1, result.getTotalElements());
        assertEquals(1, result.getContent().size());
        assertEquals("Post-Matric Scholarship Scheme", result.getContent().get(0).getSchemeName());
    }

    @Test
    @DisplayName("Should filter schemes by category")
    void shouldFilterSchemesByCategory() {
        Pageable pageable = PageRequest.of(0, 10);
        Page<Scheme> schemePage = new PageImpl<>(List.of(testScheme), pageable, 1);
        when(schemeRepository.findByCategoryIgnoreCase("Education & Learning", pageable)).thenReturn(schemePage);

        Page<SchemeDto> result = schemeService.getSchemesFiltered("Education & Learning", null, pageable);

        assertNotNull(result);
        assertEquals(1, result.getTotalElements());
        verify(schemeRepository, times(1)).findByCategoryIgnoreCase("Education & Learning", pageable);
    }
}
