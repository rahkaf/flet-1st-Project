# DOCUMENT OF EXPLANATION (DOE)

## Project Title

**Mood Journal – A Simple Mood Tracking Application Using Flet**

---

## 1. Introduction

Mental health awareness has increased significantly in recent years, and people are now more conscious of understanding their emotions and emotional patterns. A Mood Journal application helps users track their daily moods, express emotions through notes, and reflect on their mental well-being over time.

This project focuses on developing a **Mood Journal application using Flet**, a Python-based framework for building modern, cross-platform applications. The app allows users to log their mood using emojis, write short notes, and view their mood history in a clean and interactive interface.

The project emphasizes simplicity, usability, and clean design while demonstrating the practical use of Python and Flet for building real-world applications.

---

## 2. Objectives

The main objectives of the Mood Journal application are:

* To allow users to log their daily mood using emojis.
* To enable users to write short notes describing their feelings.
* To store mood entries with date and time.
* To display mood history in an organized and readable format.
* To provide a simple and user-friendly interface.
* To help users recognize emotional patterns over time.
* To demonstrate the use of Flet for GUI-based Python applications.

---

## 3. Scope of the Project

### Included Features

* Emoji-based mood selection (Happy, Sad, Angry, Calm, Excited, etc.)
* Short text notes for each mood entry
* Automatic date and time logging
* Mood history display
* Clean and responsive UI
* Local data storage (JSON or SQLite)

### Excluded Features

* User authentication
* Cloud storage
* Mood analytics or AI prediction
* Social sharing
* Notifications

---

## 4. Tools and Technologies Used

| Component            | Technology                  |
| -------------------- | --------------------------- |
| Programming Language | Python                      |
| Framework            | Flet                        |
| UI Design            | Flet Widgets                |
| Database             | JSON / SQLite               |
| IDE                  | VS Code                     |
| Platform             | Desktop (Windows/Mac/Linux) |

---

## 5. System Requirements

### Hardware Requirements

* Minimum 4GB RAM
* Intel i3 or higher processor
* 200MB free disk space

### Software Requirements

* Python 3.9+
* Flet library
* VS Code or any Python IDE
* Windows / macOS / Linux

---

## 6. System Architecture

The system follows a simple layered architecture:

1. **User Interface Layer**

   * Emoji buttons
   * Text input field
   * Save button
   * Mood history list

2. **Application Logic Layer**

   * Handles mood selection
   * Validates input
   * Stores data
   * Retrieves mood history

3. **Data Storage Layer**

   * Stores data in JSON or SQLite
   * Fields: Date, Time, Mood, Note

---

## 7. Functional Requirements

### 7.1 Mood Selection

* User can select a mood using emoji buttons
* Only one mood can be selected at a time

### 7.2 Note Entry

* User can write a short note (optional)
* Character limit can be applied

### 7.3 Save Entry

* Saves mood, note, date, and time
* Displays confirmation message

### 7.4 View History

* Displays previous mood entries
* Shows mood emoji, note, and date

### 7.5 Data Persistence

* Stores data locally
* Data remains available after app restarts

---

## 8. Non-Functional Requirements

* Simple and clean UI
* Fast response time
* Easy to use for all age groups
* Minimal resource usage
* Offline functionality

---

## 9. Application Workflow

1. User opens the application
2. User selects a mood emoji
3. User writes a short note
4. User clicks the “Save” button
5. Data is saved locally
6. Mood entry appears in history list
7. User can view past moods anytime

---

## 10. Database Design

### Sample JSON Structure

```json
{
  "date": "2026-01-29",
  "time": "10:45 AM",
  "mood": "😊",
  "note": "Feeling productive today"
}
```

### Fields Description

| Field | Type   | Description    |
| ----- | ------ | -------------- |
| date  | String | Date of entry  |
| time  | String | Time of entry  |
| mood  | String | Selected emoji |
| note  | String | User note      |

---

## 11. User Interface Description

### Main Screen

* App title at top
* Row of mood emojis
* Text input field for notes
* Save button
* Mood history section

### Design Considerations

* Soft colors
* Large emoji buttons
* Minimal text
* Mobile-friendly layout

---

## 12. Advantages of the System

* Easy to use
* Lightweight application
* Helps improve emotional awareness
* No internet required
* Beginner-friendly project

---

## 13. Limitations

* No cloud backup
* No data analytics
* No multi-user support
* Manual mood entry only

---

## 14. Future Enhancements

* Mood analytics and graphs
* AI-based mood insights
* Cloud sync
* User authentication
* Daily reminders
* Voice-based mood input

---

## 15. Conclusion

The Mood Journal application is a simple yet effective tool for tracking daily emotions. Developed using Python and Flet, the app demonstrates how modern UI applications can be built with minimal complexity. It helps users become more mindful of their emotional state while also serving as a strong academic and practical project.

This project can be further expanded with advanced features such as analytics, AI integration, and cloud storage, making it suitable for real-world deployment.

---

**End of Document**
