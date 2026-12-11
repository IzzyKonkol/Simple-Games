-- Rock Paper Scissors have to choose 1 
CREATE TABLE rock_paper_scissors (
    id INT IDENTITY(1,1) PRIMARY KEY,
    player_choice VARCHAR(8) NOT NULL CHECK (player_choice IN ('rock', 'paper', 'scissors')),
    computer_choice VARCHAR(10) NOT NULL CHECK (computer_choice IN ('rock', 'paper', 'scissors')),
    result VARCHAR(5) NOT NULL CHECK (result IN ('win', 'lose', 'draw')),
    played_at DATETIME2 DEFAULT CURRENT_TIMESTAMP
);
