package com.schemesaathi.service;

import com.schemesaathi.dto.RegisterRequestDto;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.entity.Scheme;
import com.schemesaathi.entity.User;
import com.schemesaathi.repository.SchemeRepository;
import com.schemesaathi.repository.UserRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.*;
import java.util.stream.Collectors;

@Service
public class UserService implements CommandLineRunner {

    private static final Logger log = LoggerFactory.getLogger(UserService.class);

    private final UserRepository userRepository;
    private final SchemeRepository schemeRepository;
    private final PasswordEncoder passwordEncoder;

    public UserService(UserRepository userRepository,
                       SchemeRepository schemeRepository,
                       PasswordEncoder passwordEncoder) {
        this.userRepository = userRepository;
        this.schemeRepository = schemeRepository;
        this.passwordEncoder = passwordEncoder;
    }

    @Transactional
    public User registerUser(RegisterRequestDto dto) {
        if (!dto.getPassword().equals(dto.getConfirmPassword())) {
            throw new IllegalArgumentException("Passwords do not match");
        }

        String email = dto.getEmail().trim().toLowerCase();
        if (userRepository.existsByEmail(email)) {
            throw new IllegalArgumentException("An account with this email address already exists");
        }

        if (dto.getMobileNumber() != null && !dto.getMobileNumber().isBlank()) {
            if (userRepository.existsByMobileNumber(dto.getMobileNumber().trim())) {
                throw new IllegalArgumentException("An account with this mobile number already exists");
            }
        }

        User user = new User();
        user.setFullName(dto.getFullName().trim());
        user.setEmail(email);
        user.setMobileNumber(dto.getMobileNumber() != null ? dto.getMobileNumber().trim() : null);
        user.setPassword(passwordEncoder.encode(dto.getPassword()));
        user.setState(dto.getState());
        user.setDistrict(dto.getDistrict());
        user.setAgeGroup(dto.getAgeGroup());
        user.setOccupation(dto.getOccupation());
        user.setResidenceType(dto.getResidenceType());
        user.setPreferredLanguage(dto.getPreferredLanguage());

        // Join selected categories into comma-separated string
        if (dto.getInterestedCategories() != null && !dto.getInterestedCategories().isEmpty()) {
            user.setInterestedCategories(String.join(", ", dto.getInterestedCategories()));
        }

        user.setRole("ROLE_USER");
        user.setEnabled(true);

        User saved = userRepository.save(user);
        log.info("Successfully registered new user: {} (ID: {}) with occupation: {}", 
                saved.getEmail(), saved.getId(), saved.getOccupation());
        return saved;
    }

    public Optional<User> findByEmail(String email) {
        return userRepository.findByEmail(email.trim().toLowerCase());
    }

    /**
     * Recommends relevant schemes based on the user's registered profile:
     * - Occupation / Beneficiary Group match (e.g. Student -> Education, Farmer -> Agriculture)
     * - State matching or Central schemes
     * - User's selected interested categories
     */
    public List<SchemeDto> getPersonalizedRecommendations(User user, int limit) {
        if (user == null) {
            return Collections.emptyList();
        }

        List<Scheme> allSchemes = schemeRepository.findAll();
        if (allSchemes.isEmpty()) {
            return Collections.emptyList();
        }

        String userOcc = user.getOccupation() != null ? user.getOccupation().toLowerCase() : "";
        String userState = user.getState() != null ? user.getState().toLowerCase() : "";
        Set<String> userCategories = new HashSet<>();
        if (user.getInterestedCategories() != null) {
            for (String cat : user.getInterestedCategories().split(",")) {
                userCategories.add(cat.trim().toLowerCase());
            }
        }

        // Score schemes based on profile affinity
        Map<Scheme, Integer> scoredSchemes = new HashMap<>();
        for (Scheme s : allSchemes) {
            int score = 0;
            String sCat = s.getCategory() != null ? s.getCategory().toLowerCase() : "";
            String sBen = s.getBeneficiaryGroup() != null ? s.getBeneficiaryGroup().toLowerCase() : "";
            String sState = s.getState() != null ? s.getState().toLowerCase() : "";
            String sName = s.getSchemeName() != null ? s.getSchemeName().toLowerCase() : "";

            // 1. Occupation Match (Weight 3)
            if (!userOcc.isBlank()) {
                if (sBen.contains(userOcc) || sName.contains(userOcc)) {
                    score += 3;
                }
                // Sector mapping
                if (userOcc.contains("student") && sCat.contains("education")) score += 3;
                if (userOcc.contains("farmer") && sCat.contains("agriculture")) score += 3;
                if (userOcc.contains("business") && sCat.contains("banking")) score += 3;
                if (userOcc.contains("seeker") && sCat.contains("employment")) score += 3;
            }

            // 2. Category Match (Weight 2)
            for (String uCat : userCategories) {
                if (sCat.contains(uCat) || uCat.contains(sCat)) {
                    score += 2;
                    break;
                }
            }

            // 3. State Match (Weight 1)
            if (!userState.isBlank() && sState.contains(userState)) {
                score += 1;
            }

            if (score > 0) {
                scoredSchemes.put(s, score);
            }
        }

        // Sort descending by affinity score and return top results
        return scoredSchemes.entrySet().stream()
                .sorted((a, b) -> Integer.compare(b.getValue(), a.getValue()))
                .limit(limit)
                .map(e -> SchemeDto.fromEntity(e.getKey()))
                .collect(Collectors.toList());
    }

    @Override
    public void run(String... args) {
        // Seed default demo accounts if no users exist (for easy viva examination testing)
        if (userRepository.count() == 0) {
            log.info("No registered users found. Pre-seeding default demo accounts for viva demonstration...");

            // 1. Student Demo User
            User student = new User();
            student.setFullName("Priya Sharma");
            student.setEmail("demo@schemesaathi.gov.in");
            student.setMobileNumber("9876543210");
            student.setPassword(passwordEncoder.encode("Demo@123"));
            student.setState("Karnataka");
            student.setDistrict("Bengaluru Urban");
            student.setAgeGroup("18-25 (Youth / Student)");
            student.setOccupation("Student");
            student.setResidenceType("Urban");
            student.setPreferredLanguage("English");
            student.setInterestedCategories("Education & Learning, Housing & Shelter, Banking, Financial Services & MSME");
            student.setRole("ROLE_USER");
            student.setEnabled(true);
            userRepository.save(student);

            // 2. Farmer Demo User
            User farmer = new User();
            farmer.setFullName("Ramesh Patel");
            farmer.setEmail("farmer@schemesaathi.gov.in");
            farmer.setMobileNumber("9876543211");
            farmer.setPassword(passwordEncoder.encode("Farmer@123"));
            farmer.setState("Gujarat");
            farmer.setDistrict("Ahmedabad");
            farmer.setAgeGroup("41-59 (Middle Age)");
            farmer.setOccupation("Farmer");
            farmer.setResidenceType("Rural");
            farmer.setPreferredLanguage("Hindi");
            farmer.setInterestedCategories("Agriculture, Farming & Rural, Sanitation, Clean Energy & Environment");
            farmer.setRole("ROLE_USER");
            farmer.setEnabled(true);
            userRepository.save(farmer);

            log.info("Default demo accounts created: demo@schemesaathi.gov.in (Student) and farmer@schemesaathi.gov.in (Farmer)");
        }
    }
}
