package com.schemesaathi.security;

import com.schemesaathi.entity.User;
import com.schemesaathi.repository.UserRepository;
import org.springframework.security.core.userdetails.UserDetails;
import org.springframework.security.core.userdetails.UserDetailsService;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.stereotype.Service;

import java.util.Optional;

@Service
public class CustomUserDetailsService implements UserDetailsService {

    private final UserRepository userRepository;

    public CustomUserDetailsService(UserRepository userRepository) {
        this.userRepository = userRepository;
    }

    @Override
    public UserDetails loadUserByUsername(String identifier) throws UsernameNotFoundException {
        if (identifier == null || identifier.trim().isEmpty()) {
            throw new UsernameNotFoundException("Username/Email/Mobile cannot be empty");
        }

        String trimmed = identifier.trim().toLowerCase();

        // 1. Try finding by email
        Optional<User> userOpt = userRepository.findByEmail(trimmed);

        // 2. If not found by email, try finding by mobile number
        if (userOpt.isEmpty()) {
            userOpt = userRepository.findByMobileNumber(identifier.trim());
        }

        User user = userOpt.orElseThrow(() -> 
                new UsernameNotFoundException("No registered account found with Email or Mobile: " + identifier));

        return new CustomUserDetails(user);
    }
}
