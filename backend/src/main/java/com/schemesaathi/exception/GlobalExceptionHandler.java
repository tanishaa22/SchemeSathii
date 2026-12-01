package com.schemesaathi.exception;

import jakarta.servlet.http.HttpServletRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.ui.Model;
import org.springframework.validation.BindException;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.ControllerAdvice;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.ResponseStatus;

import java.util.HashMap;
import java.util.Map;

/**
 * Centralized exception handler for SchemeSaathi web application and REST APIs.
 */
@ControllerAdvice
public class GlobalExceptionHandler {

    private static final Logger log = LoggerFactory.getLogger(GlobalExceptionHandler.class);

    private boolean isApiRequest(HttpServletRequest request) {
        String uri = request.getRequestURI();
        String accept = request.getHeader("Accept");
        return uri.startsWith("/api/") || (accept != null && accept.contains("application/json"));
    }

    @ExceptionHandler(SchemeNotFoundException.class)
    @ResponseStatus(HttpStatus.NOT_FOUND)
    public Object handleSchemeNotFound(SchemeNotFoundException ex, HttpServletRequest request, Model model) {
        log.warn("Scheme not found: {}", ex.getMessage());
        if (isApiRequest(request)) {
            Map<String, Object> body = new HashMap<>();
            body.put("status", 404);
            body.put("error", "Not Found");
            body.put("message", ex.getMessage());
            return new ResponseEntity<>(body, HttpStatus.NOT_FOUND);
        }
        model.addAttribute("errorCode", 404);
        model.addAttribute("errorTitle", "Scheme Not Found");
        model.addAttribute("errorMessage", ex.getMessage());
        return "error";
    }

    @ExceptionHandler(NlpServiceException.class)
    @ResponseStatus(HttpStatus.SERVICE_UNAVAILABLE)
    public Object handleNlpServiceException(NlpServiceException ex, HttpServletRequest request, Model model) {
        log.error("NLP Microservice communication error: {}", ex.getMessage());
        if (isApiRequest(request)) {
            Map<String, Object> body = new HashMap<>();
            body.put("status", 503);
            body.put("error", "NLP Service Unavailable");
            body.put("message", ex.getMessage());
            return new ResponseEntity<>(body, HttpStatus.SERVICE_UNAVAILABLE);
        }
        model.addAttribute("errorCode", 503);
        model.addAttribute("errorTitle", "NLP Search Service Offline");
        model.addAttribute("errorMessage", ex.getMessage());
        model.addAttribute("helpMessage", "Please ensure the Python Flask NLP microservice is running on port 5000 (cd nlp-service && python app.py).");
        return "error";
    }

    @ExceptionHandler({MethodArgumentNotValidException.class, BindException.class})
    @ResponseStatus(HttpStatus.BAD_REQUEST)
    public Object handleValidationExceptions(Exception ex, HttpServletRequest request, Model model) {
        log.warn("Validation error: {}", ex.getMessage());
        String errorMsg = "Invalid input parameters provided.";
        if (ex instanceof MethodArgumentNotValidException manv && manv.getBindingResult().getFieldError() != null) {
            errorMsg = manv.getBindingResult().getFieldError().getDefaultMessage();
        } else if (ex instanceof BindException be && be.getBindingResult().getFieldError() != null) {
            errorMsg = be.getBindingResult().getFieldError().getDefaultMessage();
        }

        if (isApiRequest(request)) {
            Map<String, Object> body = new HashMap<>();
            body.put("status", 400);
            body.put("error", "Bad Request");
            body.put("message", errorMsg);
            return new ResponseEntity<>(body, HttpStatus.BAD_REQUEST);
        }
        model.addAttribute("errorCode", 400);
        model.addAttribute("errorTitle", "Invalid Request");
        model.addAttribute("errorMessage", errorMsg);
        return "error";
    }

    @ExceptionHandler(Exception.class)
    @ResponseStatus(HttpStatus.INTERNAL_SERVER_ERROR)
    public Object handleGenericException(Exception ex, HttpServletRequest request, Model model) {
        log.error("Unhandled server exception: {}", ex.getMessage(), ex);
        if (isApiRequest(request)) {
            Map<String, Object> body = new HashMap<>();
            body.put("status", 500);
            body.put("error", "Internal Server Error");
            body.put("message", "An unexpected error occurred while processing your request.");
            return new ResponseEntity<>(body, HttpStatus.INTERNAL_SERVER_ERROR);
        }
        model.addAttribute("errorCode", 500);
        model.addAttribute("errorTitle", "Unexpected Application Error");
        model.addAttribute("errorMessage", "An error occurred while processing your request. Please check application logs.");
        return "error";
    }
}
