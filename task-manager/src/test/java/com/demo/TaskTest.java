
package com.demo;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class TaskTest {

    @Test
    void shouldCreateTask() {
        Task task = new Task(1, "Learn Jenkins");

        assertEquals(1, task.getId());
        assertEquals("Learn Jenkins", task.getTitle());
        assertFalse(task.isCompleted());
    }

    @Test
    void shouldCompleteTask() {
        Task task = new Task(2, "Learn Maven");

        task.complete();

        assertTrue(task.isCompleted());
    }

    @Test
    void shouldRejectEmptyTitle() {
        assertThrows(
            IllegalArgumentException.class,
            () -> new Task(3, "")
        );
    }

    @Test
    void shouldRejectNullTitle() {
        assertThrows(
            IllegalArgumentException.class,
            () -> new Task(4, null)
        );
    }
}
