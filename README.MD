# 🎮 Rock Paper Scissor Game

A fun and interactive Rock Paper Scissor game with two versions: a graphical user interface (GUI) and a command-line interface (CLI).

## 📸 Features

### GUI Version (`rock_paper_scissor_gui.py`)
- 🎨 Modern dark-themed interface built with Tkinter
- 🏆 Real-time score tracking for player vs. computer
- 🎭 Visual feedback with emojis for each choice
- 🔄 Reset score functionality
- 🎯 Intuitive button-based controls
- 📊 Results display showing choices and outcomes

### CLI Version (`rock_paper_scissor.py`)
- 💻 Text-based command-line interface
- ⚡ Quick and lightweight gameplay
- 🏅 Score tracking system
- ⌨️ Shorthand input support (r/rock, p/paper, s/scissor)
- 🔄 Continuous play until user exits

## 🚀 Getting Started

### Prerequisites
- Python 3.6 or higher
- Tkinter (usually comes with Python)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/gutembergborges/rock-paper-scissor.git
cd rock-paper-scissor
```
2. No additional dependencies needed! Just Python 😉

### Usage

#### GUI Version
Run the graphical game:
```bash
python rock_paper_scissor_gui.py
```

Then:
1. Click the **ROCK**, **PAPER**, or **SCISSOR** button to make your choice
2. The computer makes its random choice
3. Results and scores update automatically
4. Click **Reset Score** to start over, or **Quit** to exit

#### CLI Version
Run the command-line game:
```bash
python rock_paper_scissor.py
```

Then:
1. Enter your choice: `r` or `rock`, `p` or `paper`, `s` or `scissor`
2. Computer makes its random choice
3. Results and scores display in the terminal
4. Type `quit` or `q` to exit the game

## 🎯 Game Rules

Everybody knows 😪 but I prefer sin by to excess instead to less 🤣
- **Rock** beats **Scissor** ✂️
- **Paper** beats **Rock** 🪨
- **Scissor** beats **Paper** 📄
- Same choices result in a **Tie** 🤝

## 🏗️ Project Structure

```
rock-paper-scissor/
├── rock_paper_scissor_gui.py  # GUI version (Tkinter)
├── rock_paper_scissor.py      # CLI version (Command-line)
└── README.md         # This file
```

## 💻 Code Overview

### Core Functions (Shared Logic)

**`get_computer_choice()`**
- Randomly selects rock, paper, or scissor for the computer

**`determine_winner(player_choice, computer_choice)`**
- Compares choices and returns: `'player'`, `'computer'`, or `'tie'`

### GUI Implementation
- **`RockPaperScissorGame` class** - Handles all GUI elements and game logic
- **`create_widgets()`** - Sets up all visual components
- **`play()`** - Executes game logic when a button is clicked
- **`reset_score()`** - Resets the score counter

### CLI Implementation
- **`main()`** - Game loop that handles user input and game flow

## 📝 Example Gameplay

### CLI Example:
```
Enter your choice (r/rock, p/paper, s/scissor) or 'quit' to exit: rock
Computer chose: scissor
You win this round!
Score - You: 1, Computer: 0
```

### GUI:
- Click buttons to play
- Watch results update in real-time
- Visual colors indicate win/loss/tie outcomes

## 🛠️ Technologies Used

- **Python 3** - Core language
- **Tkinter** - GUI framework
- **Random module** - Computer choice generation

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any improvements!

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

[Gutemberg de Almeida Borges/@gutembergborges]

## 🎓 Learning Resources

This project demonstrates:
- Object-oriented programming (OOP) with classes
- GUI development with Tkinter
- Game logic and state management
- User input validation
- Random selection

Enjoy playing! 🎉