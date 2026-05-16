# Ping Pong Game

A classic Ping Pong game built with Python using the Turtle graphics module. This project demonstrates object-oriented programming (OOP) principles, modular code organization, and game development concepts.

## Overview

This is a two-player Ping Pong game where players control paddles to hit a ball back and forth across the screen. The game features scorekeeping with match tracking, ball acceleration, and professional ping pong rules including deuce handling.

## Features

- **Two-Player Gameplay**: One player controls the left paddle, the other controls the right paddle
- **Responsive Controls**: Smooth paddle movement with keyboard controls
- **Ball Physics**: Ball bounces off walls and paddles with increasing speed as rallies continue
- **Scoring System**:
  - Games are played to 5 points (short format)
  - Deuce rule: At 4-4, players must win by a 2-point lead
  - Match format: Best of five (first to win 3 games wins the match)
- **Service Alternation**: Implements official ping pong serve rules with alternating service between players
- **Visual Feedback**: Yellow scoreboard displaying current score and match progress

## Project Structure

The project is organized using OOP principles with four main classes, each in a separate file:

- **`main.py`**: Game loop and main logic - handles collisions, scoring, and game flow
- **`ball.py`**: Ball class - manages ball movement, bouncing, and repositioning
- **`paddles.py`**: Paddle class - controls paddle movement with boundary detection
- **`score.py`**: Score class - tracks scores, games won, and match rules enforcement

## Controls

| Player           | Action    | Key        |
| ---------------- | --------- | ---------- |
| **Right Paddle** | Move Up   | Arrow Up   |
| **Right Paddle** | Move Down | Arrow Down |
| **Left Paddle**  | Move Up   | W          |
| **Left Paddle**  | Move Down | S          |

## Game Rules

1. **Serving**: Players alternate serves every 2 points (or every 1 point during deuce)
2. **Winning a Game**: First player to reach 5 points with a 2-point lead wins
3. **Deuce**: When score reaches 4-4, players must win by 2 points
4. **Winning the Match**: First player to win 3 games wins the match
5. **Ball Acceleration**: Ball speed increases slightly with each paddle hit for increased difficulty

## Installation

### Requirements

- Python 3.x
- No external dependencies (uses built-in `turtle` module)

### Running the Game

```bash
python main.py
```

## Technical Highlights

- **OOP Design**: Demonstrates inheritance (all classes inherit from `Turtle`), encapsulation, and separation of concerns
- **Game Physics**: Implements collision detection and ball reflection mechanics
- **Code Organization**: Modular structure with clear responsibility division
- **Game Constants**: Configurable parameters for easy difficulty adjustment

## Learning Outcomes

This project reinforces:

- Object-oriented programming concepts and class design
- Code modularization and file organization
- Game loop implementation
- Collision detection algorithms
- Event handling with keyboard input
- Game state management and scorekeeping logic
![alt text](0204-ezgif.com-video-to-gif-converter.gif)