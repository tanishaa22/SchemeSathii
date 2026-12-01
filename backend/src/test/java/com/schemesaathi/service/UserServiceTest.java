package com.schemesaathi.service;

import com.schemesaathi.dto.RegisterRequestDto;
import com.schemesaathi.dto.SchemeDto;
import com.schemesaathi.entity.Scheme;
import com.schemesaathi.entity.User;
import com.schemesaathi.repository.SchemeRepository;
import com.schemesaathi.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.crypto.password.PasswordEncoder;

import java.util.List;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class UserServiceTest {

    @Mock
    private UserRepository userRepository;

    @Mock
    private SchemeRepository schemeRepository;

    @Mock
    private PasswordEncoder passwordEncoder;

    @InjectMocks
    private UserService userService;

    private RegisterRequestDto testDto;

    @BeforeEach
    void setUp() {
        testDto = new RegisterRequestDto();
        testDto.setFullName("Priya Sharma");
        testDto.setEmail("priya@example.com");
        testDto.setMobileNumber("9876543210");
        testDto.setPassword("Secret@123");
        testDto.setConfirmPassword("Secret@123");
        testDto.setState("Karnataka");
        testDto.setDistrict("Bengaluru");
        testDto.setAgeGroup("18-25 (Youth / Student)");
        testDto.setOccupation("Student");
        testDto.setResidenceType("Urban");
        testDto.setPreferredLanguage("English");
        testDto.setInterestedCategories(List.of("Education & Learning"));
    }

    @Test
    @DisplayName("Should register new user successfully with BCrypt encoded password")
    void shouldRegisterNewUser() {
        when(userRepository.existsByEmail("priya@example.com")).thenReturn(false);
        when(passwordEncoder.encode("Secret@123")).thenReturn("BCRYPT_HASHED_PASSWORD");
        when(userRepository.save(any(User.class))).thenAnswer(invocation -> invocation.getArgument(0));

        User user = userService.registerUser(testDto);

        assertNotNull(user);
        assertEquals("Priya Sharma", user.getFullName());
        assertEquals("priya@example.com", user.getEmail());
        assertEquals("BCRYPT_HASHED_PASSWORD", user.getPassword());
        assertEquals("Student", user.getOccupation());
        assertTrue(user.getInterestedCategories().contains("Education & Learning"));
        verify(userRepository, times(1)).save(any(User.class));
    }

    @Test
    @DisplayName("Should reject registration when passwords do not match")
    void shouldRejectMismatchingPasswords() {
        testDto.setConfirmPassword("DifferentPassword@123");

        IllegalArgumentException ex = assertThrows(IllegalArgumentException.class, () -> {
            userService.registerUser(testDto);
        });

        assertTrue(ex.getMessage().contains("do not match"));
        verify(userRepository, never()).save(any(User.class));
    }

    @Test
    @DisplayName("Should reject registration when email is already taken")
    void shouldRejectDuplicateEmail() {
        when(userRepository.existsByEmail("priya@example.com")).thenReturn(true);

        IllegalArgumentException ex = assertThrows(IllegalArgumentException.class, () -> {
            userService.registerUser(testDto);
        });

        assertTrue(ex.getMessage().contains("already exists"));
        verify(userRepository, never()).save(any(User.class));
    }

    @Test
    @DisplayName("Should provide personalized recommendations matching student profile")
    void shouldRecommendSchemesBasedOnProfile() {
        User user = new User();
        user.setFullName("Priya Sharma");
        user.setOccupation("Student");
        user.setState("Karnataka");
        user.setInterestedCategories("Education & Learning");

        Scheme eduScheme = new Scheme();
        eduScheme.setId(1L);
        eduScheme.setSchemeName("Post-Matric Scholarship Scheme for SC Students");
        eduScheme.setCategory("Education & Learning");
        eduScheme.setBeneficiaryGroup("Students");
        eduScheme.setState("All India (Central)");

        Scheme agriScheme = new Scheme();
        agriScheme.setId(2L);
        agriScheme.setSchemeName("PM-KISAN");
        agriScheme.setCategory("Agriculture");
        agriScheme.setBeneficiaryGroup("Farmers");
        agriScheme.setState("All India (Central)");

        when(schemeRepository.findAll()).thenReturn(List.of(eduScheme, agriScheme));

        List<SchemeDto> recs = userService.getPersonalizedRecommendations(user, 3);

        assertNotNull(recs);
        assertFalse(recs.isEmpty());
        assertEquals("Post-Matric Scholarship Scheme for SC Students", recs.get(0).getSchemeName());
    }
}
