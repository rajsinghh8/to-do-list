package com.example.app.repository;

import com.example.app.entity.Todo;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;

import java.util.Optional;
import java.util.UUID;

public interface TodoRepository extends JpaRepository<Todo, UUID>, JpaSpecificationExecutor<Todo> {
    Optional<Todo> findByIdAndUserIdAndDeletedFalse(UUID id, UUID userId);
}
