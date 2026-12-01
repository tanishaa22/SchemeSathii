package com.schemesaathi.repository;

import com.schemesaathi.entity.Scheme;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

/**
 * Spring Data JPA Repository for Government Welfare Schemes.
 */
@Repository
public interface SchemeRepository extends JpaRepository<Scheme, Long> {

    Optional<Scheme> findBySchemeNameIgnoreCase(String schemeName);

    Page<Scheme> findByCategoryIgnoreCase(String category, Pageable pageable);

    Page<Scheme> findByStateIgnoreCase(String state, Pageable pageable);

    Page<Scheme> findByCategoryIgnoreCaseAndStateIgnoreCase(String category, String state, Pageable pageable);

    @Query("SELECT DISTINCT s.category FROM Scheme s WHERE s.category IS NOT NULL AND s.category != '' ORDER BY s.category ASC")
    List<String> findDistinctCategories();

    @Query("SELECT DISTINCT s.state FROM Scheme s WHERE s.state IS NOT NULL AND s.state != '' ORDER BY s.state ASC")
    List<String> findDistinctStates();

    @Query("SELECT s.category, COUNT(s) FROM Scheme s GROUP BY s.category ORDER BY COUNT(s) DESC")
    List<Object[]> countSchemesByCategory();

    @Query("SELECT s.state, COUNT(s) FROM Scheme s GROUP BY s.state ORDER BY COUNT(s) DESC")
    List<Object[]> countSchemesByState();
}
