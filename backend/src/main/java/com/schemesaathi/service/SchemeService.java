package com.schemesaathi.service;

import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.entity.Scheme;
import com.schemesaathi.exception.SchemeNotFoundException;
import com.schemesaathi.repository.SchemeRepository;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

/**
 * Service managing database operations for Government Welfare Schemes.
 */
@Service
@Transactional(readOnly = true)
public class SchemeService {

    private final SchemeRepository schemeRepository;

    public SchemeService(SchemeRepository schemeRepository) {
        this.schemeRepository = schemeRepository;
    }

    public Page<SchemeDto> getAllSchemes(Pageable pageable) {
        return schemeRepository.findAll(pageable).map(SchemeDto::fromEntity);
    }

    public Page<SchemeDto> getSchemesFiltered(String category, String state, Pageable pageable) {
        boolean hasCategory = category != null && !category.trim().isEmpty() && !category.equalsIgnoreCase("All");
        boolean hasState = state != null && !state.trim().isEmpty() && !state.equalsIgnoreCase("All");

        if (hasCategory && hasState) {
            return schemeRepository.findByCategoryIgnoreCaseAndStateIgnoreCase(category.trim(), state.trim(), pageable)
                    .map(SchemeDto::fromEntity);
        } else if (hasCategory) {
            return schemeRepository.findByCategoryIgnoreCase(category.trim(), pageable)
                    .map(SchemeDto::fromEntity);
        } else if (hasState) {
            return schemeRepository.findByStateIgnoreCase(state.trim(), pageable)
                    .map(SchemeDto::fromEntity);
        } else {
            return schemeRepository.findAll(pageable).map(SchemeDto::fromEntity);
        }
    }

    public SchemeDto getSchemeById(Long id) {
        Scheme scheme = schemeRepository.findById(id)
                .orElseThrow(() -> new SchemeNotFoundException("Scheme with ID " + id + " does not exist."));
        return SchemeDto.fromEntity(scheme);
    }

    public List<String> getCategories() {
        return schemeRepository.findDistinctCategories();
    }

    public List<String> getStates() {
        return schemeRepository.findDistinctStates();
    }

    public long getTotalCount() {
        return schemeRepository.count();
    }

    @Transactional
    public Scheme save(Scheme scheme) {
        return schemeRepository.save(scheme);
    }

    @Transactional
    public List<Scheme> saveAll(Iterable<Scheme> schemes) {
        return schemeRepository.saveAll(schemes);
    }
}
