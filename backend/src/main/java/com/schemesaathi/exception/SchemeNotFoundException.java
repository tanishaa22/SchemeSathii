package com.schemesaathi.exception;

public class SchemeNotFoundException extends RuntimeException {
    public SchemeNotFoundException(String message) {
        super(message);
    }
}
