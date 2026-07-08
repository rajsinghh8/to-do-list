package com.example.app.controller;

import com.example.app.dto.TodoRequest;
import com.example.app.dto.TodoResponse;
import com.example.app.entity.TodoPriority;
import com.example.app.entity.TodoStatus;
import com.example.app.entity.User;
import com.example.app.service.AuthService;
import com.example.app.service.TodoService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import org.springframework.data.domain.Page;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PatchMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.time.LocalDate;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/todos")
@Tag(name = "Todos")
public class TodoController {
    private final TodoService todoService;
    private final AuthService authService;

    public TodoController(TodoService todoService, AuthService authService) {
        this.todoService = todoService;
        this.authService = authService;
    }

    @PostMapping
    @Operation(summary = "Create a todo")
    public ResponseEntity<TodoResponse> createTodo(@RequestHeader("Authorization") String authorization,
                                                   @Valid @RequestBody TodoRequest request) {
        User user = authService.requireUser(authorization);
        return ResponseEntity.status(HttpStatus.CREATED).body(todoService.createTodo(user, request));
    }

    @GetMapping
    @Operation(summary = "List todos")
    public ResponseEntity<Page<TodoResponse>> listTodos(@RequestHeader("Authorization") String authorization,
                                                        @RequestParam(required = false) TodoStatus status,
                                                        @RequestParam(required = false) TodoPriority priority,
                                                        @RequestParam(required = false) LocalDate dueDate,
                                                        @RequestParam(defaultValue = "0") int offset,
                                                        @RequestParam(defaultValue = "20") int limit) {
        User user = authService.requireUser(authorization);
        return ResponseEntity.ok(todoService.listTodos(user, status, priority, dueDate, offset, limit));
    }

    @GetMapping("/{id}")
    @Operation(summary = "Get todo by id")
    public ResponseEntity<TodoResponse> getTodo(@RequestHeader("Authorization") String authorization,
                                                @PathVariable UUID id) {
        User user = authService.requireUser(authorization);
        return ResponseEntity.ok(todoService.getTodo(user, id));
    }

    @PutMapping("/{id}")
    @Operation(summary = "Update todo")
    public ResponseEntity<TodoResponse> updateTodo(@RequestHeader("Authorization") String authorization,
                                                   @PathVariable UUID id,
                                                   @Valid @RequestBody TodoRequest request) {
        User user = authService.requireUser(authorization);
        return ResponseEntity.ok(todoService.updateTodo(user, id, request));
    }

    @PatchMapping("/{id}/done")
    @Operation(summary = "Mark todo as completed")
    public ResponseEntity<TodoResponse> completeTodo(@RequestHeader("Authorization") String authorization,
                                                     @PathVariable UUID id) {
        User user = authService.requireUser(authorization);
        return ResponseEntity.ok(todoService.completeTodo(user, id));
    }

    @DeleteMapping("/{id}")
    @Operation(summary = "Delete todo")
    public ResponseEntity<Void> deleteTodo(@RequestHeader("Authorization") String authorization,
                                           @PathVariable UUID id) {
        User user = authService.requireUser(authorization);
        todoService.deleteTodo(user, id);
        return ResponseEntity.noContent().build();
    }
}
