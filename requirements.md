# Requirements Document

## 1. Scope Summary
This document outlines the requirements for a minimal but high-quality microblogging web application. The application will allow users to create profiles, post short text updates, view a global chronological feed of posts, like posts, and reply to posts (one level deep). The system will include user authentication and profile viewing capabilities. The application is designed for demo-scale performance and excludes features such as private messaging, retweets, and follower graphs.

## 2. Functional Requirements

### User Profile
1. The system SHALL allow users to create a user profile with a unique username and optional bio (maximum 160 characters).
2. The system SHALL allow users to log in to their profile using a username and password.
3. The system SHALL allow users to view their own profile, including their bio and posts.
4. The system SHALL allow users to view other users' profiles, including their bio and posts.

### Posting Updates
5. The system SHALL allow users to post short text updates with a maximum length of 280 characters.
6. The system SHALL display all posts in a global chronological feed, sorted by creation time (newest first).

### Interactions
7. The system SHALL allow users to like posts, with each user able to like a post only once.
8. The system SHALL allow users to reply to posts, with replies limited to one level deep.

### Logging
9. The system SHALL log all user actions (e.g., creating posts, liking posts, replying to posts, logging in) with timestamps in ISO 8601 format.
10. The system SHALL export logs in both JSON and Markdown formats.

### Testing
11. The system SHALL include automated tests for all major features, including user profile creation, posting updates, viewing the feed, liking posts, and replying to posts.

## 3. Non-Functional Requirements
1. The system SHALL be highly performant for a demo-scale application, supporting up to 1,000 users and 10,000 posts.
2. The system SHALL have a clean and intuitive user interface.
3. The system SHALL ensure data consistency and integrity.
4. The system SHALL be secure, ensuring user data (e.g., passwords) is encrypted.
5. The system SHALL be maintainable, with clear and modular code.
6. The system SHALL include comprehensive logging for debugging and monitoring.

## 4. Acceptance Criteria

### User Profile
- Users can create a profile with a unique username and optional bio.
- Users can log in to their profile using a username and password.
- Users can view their own profile and see their bio and posts.
- Users can view other users' profiles and see their bio and posts.

### Posting Updates
- Users can post text updates up to 280 characters.
- The global feed displays all posts in reverse chronological order.

### Interactions
- Users can like posts, and the like count updates immediately.
- Users can reply to posts, and replies are displayed below the original post.
- Replies are limited to one level deep.

### Logging
- All user actions are logged with timestamps in ISO 8601 format.
- Logs can be exported in both JSON and Markdown formats.

### Testing
- Automated tests verify the functionality of user profile creation, posting updates, viewing the feed, liking posts, and replying to posts.

### Performance
- The system performs efficiently with up to 1,000 users and 10,000 posts.