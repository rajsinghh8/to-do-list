package com.example.app.service;

import com.example.app.dto.TodoRequest;
import com.example.app.dto.TodoResponse;
import com.example.app.entity.Todo;
import com.example.app.entity.TodoPriority;
import com.example.app.entity.TodoStatus;
import com.example.app.entity.User;
import com.example.app.repository.TodoRepository;
import jakarta.persistence.criteria.Predicate;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Sort;
import org.springframework.data.jpa.domain.Specification;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.web.server.ResponseStatusException;

import java.time.Instant;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

@Service
public class TodoService {
    private final TodoRepository todoRepository;

    public TodoService(TodoRepository todoRepository) {
        this.todoRepository = todoRepository;
    }

    public TodoResponse createTodo(User user, TodoRequest request) {
        Todo todo = new Todo();
        todo.setTitle(request.getTitle().trim());
        todo.setDescription(request.getDescription());
        todo.setStatus(request.getStatus() == null ? TodoStatus.PENDING : request.getStatus());
        todo.setPriority(request.getPriority() == null ? TodoPriority.MEDIUM : request.getPriority());
        todo.setDueDate(request.getDueDate());
        todo.setUser(user);
        Todo saved = todoRepository.save(todo);
        return toResponse(saved);
    }

    public Page<TodoResponse> listTodos(User user, TodoStatus status, TodoPriority priority, LocalDate dueDate,
                                       int offset, int limit) {
        int page = offset / limit;
        Specification<Todo> spec = (root, query, cb) -> {
            List<Predicate> predicates = new ArrayList<>();
            predicates.add(cb.equal(root.get("user").get("id"), user.getId()));
            predicates.add(cb.isFalse(root.get("deleted")));
            if (status != null) {
                predicates.add(cb.equal(root.get("status"), status));
            }
            if (priority != null) {
                predicates.add(cb.equal(root.get("priority"), priority));
            }
            if (dueDate != null) {
                predicates.add(cb.equal(root.get("dueDate"), dueDate));
            }
            return cb.and(predicates.toArray(new Predicate[0]));
        };
        PageRequest pageable = PageRequest.of(page, limit, Sort.by(Sort.Direction.DESC, "createdAt"));
        return todoRepository.findAll(spec, pageable).map(this::toResponse);
    }

    public TodoResponse getTodo(User user, UUID id) {
        Todo todo = todoRepository.findByIdAndUserIdAndDeletedFalse(id, user.getId())
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Todo not found"));
        return toResponse(todo);
    }

    public TodoResponse updateTodo(User user, UUID id, TodoRequest request) {
        Todo todo = todoRepository.findByIdAndUserIdAndDeletedFalse(id, user.getId())
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Todo not found"));
        todo.setTitle(request.getTitle().trim());
        todo.setDescription(request.getDescription());
        if (request.getStatus() != null) {
            todo.setStatus(request.getStatus());
        }
        if (request.getPriority() != null) {
            todo.setPriority(request.getPriority());
        }
        if (request.getDueDate() != null) {
            todo.setDueDate(request.getDueDate());
        }
        Todo saved = todoRepository.save(todo);
        return toResponse(saved);
    }

    public TodoResponse completeTodo(User user, UUID id) {
        Todo todo = todoRepository.findByIdAndUserIdAndDeletedFalse(id, user.getId())
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Todo not found"));
        todo.setStatus(TodoStatus.COMPLETED);
        todo.setCompletedAt(Instant.now());
        Todo saved = todoRepository.save(todo);
        return toResponse(saved);
    }

    public void deleteTodo(User user, UUID id) {
        Todo todo = todoRepository.findByIdAndUserIdAndDeletedFalse(id, user.getId())
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Todo not found"));
        todo.setDeleted(true);
        todoRepository.save(todo);
    }

    private TodoResponse toResponse(Todo todo) {
        TodoResponse response = new TodoResponse();
        response.setId(todo.getId());
        response.setTitle(todo.getTitle());
        response.setDescription(todo.getDescription());
        response.setStatus(todo.getStatus());
        response.setPriority(todo.getPriority());
        response.setDueDate(todo.getDueDate());
        response.setCreatedAt(todo.getCreatedAt());
        response.setUpdatedAt(todo.getUpdatedAt());
        response.setCompletedAt(todo.getCompletedAt());
        response.setUserId(todo.getUser().getId());
        return response;
    }
}
