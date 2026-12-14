from IPython.display import HTML, display

display(HTML(r"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

#rps-game {
    --bg: #080811;
    --card: rgba(20, 20, 39, 0.85);
    --purple: #a855f7;
    --cyan: #22d3ee;
    --green: #34d399;
    --red: #fb7185;
    --text: #f8fafc;
    --muted: #85859f;

    font-family: 'Inter', sans-serif;
    background: var(--bg);
    color: var(--text);
    width: 100%;
    max-width: 1000px;
    margin: 0 auto;
    padding: 25px 20px;
    box-sizing: border-box;
    border-radius: 24px;
    overflow: hidden;
    position: relative;
}

#rps-game * {
    box-sizing: border-box;
}

#rps-game button {
    font-family: inherit;
    cursor: pointer;
    border: none;
}

#rps-game .ambient {
    position: absolute;
    width: 300px;
    height: 300px;
    border-radius: 50%;
    filter: blur(100px);
    opacity: .13;
    pointer-events: none;
    animation: rpsFloat 8s infinite alternate ease-in-out;
}

#rps-game .ambient.one {
    background: #a855f7;
    top: -150px;
    left: -100px;
}

#rps-game .ambient.two {
    background: #22d3ee;
    bottom: -150px;
    right: -100px;
    animation-delay: -4s;
}

@keyframes rpsFloat {
    from { transform: translate(0, 0); }
    to { transform: translate(60px, 40px); }
}

#rps-game .content {
    position: relative;
    z-index: 1;
}

#rps-game .header {
    text-align: center;
    margin-bottom: 25px;
}

#rps-game .badge {
    display: inline-block;
    border: 1px solid #34234b;
    background: #171022;
    color: #c084fc;
    padding: 7px 13px;
    border-radius: 50px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 15px;
}

#rps-game h1 {
    font-size: clamp(25px, 5vw, 42px);
    font-weight: 900;
    letter-spacing: -2px;
    margin: 0;
    line-height: 1.2;
}

#rps-game h1 span {
    background: linear-gradient(90deg, #c084fc, #22d3ee);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}

#rps-game .subtitle {
    color: var(--muted);
    font-size: 12px;
    margin-top: 10px;
    letter-spacing: 1px;
}

#rps-game .scoreboard {
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    align-items: center;
    gap: 12px;
    background: linear-gradient(135deg, #171729, #10101b);
    border: 1px solid #292940;
    border-radius: 20px;
    padding: 22px;
    margin-bottom: 20px;
    box-shadow: 0 15px 40px #00000025;
}

#rps-game .score {
    text-align: center;
}

#rps-game .score-name {
    font-size: 10px;
    color: var(--muted);
    font-weight: 800;
    letter-spacing: 2px;
}

#rps-game .score-number {
    font-size: clamp(35px, 7vw, 55px);
    font-weight: 900;
    margin: 5px 0;
    line-height: 1.1;
}

#rps-game .player-score {
    color: var(--cyan);
    text-shadow: 0 0 25px #22d3ee30;
}

#rps-game .computer-score {
    color: var(--purple);
    text-shadow: 0 0 25px #a855f730;
}

#rps-game .vs {
    color: #55556e;
    font-size: 12px;
    font-weight: 900;
}

#rps-game .stats {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin-bottom: 20px;
}

#rps-game .stat {
    background: #11111d;
    border: 1px solid #25253a;
    border-radius: 14px;
    padding: 14px 5px;
    text-align: center;
    transition: .25s;
}

#rps-game .stat:hover {
    border-color: #7544a9;
    transform: translateY(-3px);
}

#rps-game .stat-title {
    color: var(--muted);
    font-size: 9px;
    font-weight: 800;
    letter-spacing: 1px;
}

#rps-game .stat-number {
    font-size: 23px;
    font-weight: 800;
    margin-top: 6px;
}

#rps-game .green { color: var(--green); }
#rps-game .red { color: var(--red); }
#rps-game .yellow { color: #fbbf24; }
#rps-game .purple { color: #c084fc; }

#rps-game .battle {
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    gap: 12px;
    align-items: center;
    margin-bottom: 20px;
}

#rps-game .battle-card {
    background: linear-gradient(145deg, #171725, #10101a);
    border: 1px solid #29293d;
    border-radius: 18px;
    padding: 20px 10px;
    text-align: center;
    min-width: 0;
    transition: .3s;
}

#rps-game .battle-card.winner {
    border-color: var(--green);
    box-shadow: 0 0 30px #34d39920;
}

#rps-game .battle-title {
    font-size: 9px;
    font-weight: 800;
    color: var(--muted);
    letter-spacing: 1.5px;
}

#rps-game .battle-emoji {
    font-size: clamp(42px, 8vw, 65px);
    margin: 15px 0;
    display: block;
    transition: transform .3s;
}

#rps-game .battle-emoji.reveal {
    animation: rpsReveal .4s ease-out;
}

@keyframes rpsReveal {
    0% { transform: scale(.3) rotate(-30deg); opacity: 0; }
    70% { transform: scale(1.2) rotate(8deg); }
    100% { transform: scale(1) rotate(0); opacity: 1; }
}

#rps-game .battle-name {
    font-size: 11px;
    font-weight: 700;
    color: #d1d5db;
}

#rps-game .versus {
    font-size: 13px;
    font-weight: 900;
    color: #77778e;
}

#rps-game .result {
    text-align: center;
    min-height: 70px;
    margin-bottom: 15px;
}

#rps-game .result-title {
    font-size: clamp(22px, 4vw, 30px);
    font-weight: 900;
    letter-spacing: 1px;
    transition: .2s;
}

#rps-game .result-description {
    font-size: 11px;
    color: var(--muted);
    margin-top: 7px;
}

#rps-game .choices-title {
    text-align: center;
    color: var(--muted);
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 800;
    margin-bottom: 12px;
}

#rps-game .choices {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-bottom: 20px;
}

#rps-game .choice {
    background: linear-gradient(145deg, #1a1a2b, #11111c);
    border: 1px solid #303047;
    border-radius: 16px;
    padding: 16px 5px;
    color: white;
    transition: .25s;
    position: relative;
    overflow: hidden;
}

#rps-game .choice:hover {
    transform: translateY(-5px);
    border-color: var(--purple);
    box-shadow: 0 8px 30px #a855f720;
}

#rps-game .choice:active {
    transform: scale(.95);
}

#rps-game .choice:disabled {
    opacity: .5;
    cursor: wait;
}

#rps-game .choice-emoji {
    font-size: 35px;
    display: block;
    margin-bottom: 8px;
}

#rps-game .choice-name {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}

#rps-game .bottom {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-bottom: 20px;
}

#rps-game .streak {
    color: var(--muted);
    font-size: 11px;
}

#rps-game .streak strong {
    color: #c084fc;
}

#rps-game .reset {
    background: #241522;
    color: #fb7185;
    border: 1px solid #4b2637;
    border-radius: 10px;
    padding: 11px 17px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
    transition: .2s;
}

#rps-game .reset:hover {
    background: #fb7185;
    color: #111;
    box-shadow: 0 0 20px #fb718530;
}

#rps-game .history {
    background: #10101a;
    border: 1px solid #25253a;
    border-radius: 16px;
    padding: 16px;
}

#rps-game .history-heading {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
}

#rps-game .history-heading span:first-child {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.5px;
}

#rps-game .history-heading span:last-child {
    font-size: 9px;
    color: var(--muted);
}

#rps-game .history-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

#rps-game .history-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    background: #171725;
    border-radius: 9px;
    padding: 11px;
    font-size: 10px;
    animation: rpsSlide .3s ease-out;
}

@keyframes rpsSlide {
    from { opacity: 0; transform: translateY(-8px); }
    to { opacity: 1; transform: translateY(0); }
}

#rps-game .history-result {
    font-weight: 800;
}

#rps-game .empty {
    text-align: center;
    color: #55556d;
    padding: 15px;
    font-size: 11px;
}

#rps-game .footer {
    text-align: center;
    color: #45455b;
    font-size: 9px;
    letter-spacing: 2px;
    margin-top: 20px;
}

@media (max-width: 550px) {
    #rps-game {
        padding: 20px 12px;
    }

    #rps-game .scoreboard {
        padding: 17px 8px;
    }

    #rps-game .stats {
        grid-template-columns: repeat(2, 1fr);
    }

    #rps-game .battle {
        gap: 6px;
    }

    #rps-game .battle-card {
        padding: 15px 5px;
    }

    #rps-game .choices {
        gap: 7px;
    }

    #rps-game .choice {
        padding: 13px 3px;
    }
}
</style>
</head>

<body style="margin:0;background:#080811;">

<div id="rps-game">

<div class="ambient one"></div>
<div class="ambient two"></div>

<div class="content">

    <div class="header">
        <div class="badge">✦ ARCADE CLASSICS</div>
        <h1>ROCK <span>PAPER</span><br>SCISSORS</h1>
        <div class="subtitle">THE ULTIMATE BATTLE OF CHOICES</div>
    </div>

    <div class="scoreboard">
        <div class="score">
            <div class="score-name">YOU</div>
            <div class="score-number player-score" id="rps-player-score">0</div>
            <div class="score-name">PLAYER</div>
        </div>

        <div class="vs">VS</div>

        <div class="score">
            <div class="score-name">COMPUTER</div>
            <div class="score-number computer-score" id="rps-computer-score">0</div>
            <div class="score-name">CPU</div>
        </div>
    </div>

    <div class="stats">
        <div class="stat">
            <div class="stat-title">WINS</div>
            <div class="stat-number green" id="rps-wins">0</div>
        </div>
        <div class="stat">
            <div class="stat-title">LOSSES</div>
            <div class="stat-number red" id="rps-losses">0</div>
        </div>
        <div class="stat">
            <div class="stat-title">DRAWS</div>
            <div class="stat-number yellow" id="rps-draws">0</div>
        </div>
        <div class="stat">
            <div class="stat-title">ROUNDS</div>
            <div class="stat-number purple" id="rps-rounds">0</div>
        </div>
    </div>

    <div class="battle">
        <div class="battle-card" id="rps-player-card">
            <div class="battle-title">YOUR MOVE</div>
            <span class="battle-emoji" id="rps-player-emoji">❔</span>
            <div class="battle-name" id="rps-player-name">Waiting...</div>
        </div>

        <div class="versus">VS</div>

        <div class="battle-card" id="rps-computer-card">
            <div class="battle-title">COMPUTER</div>
            <span class="battle-emoji" id="rps-computer-emoji">❔</span>
            <div class="battle-name" id="rps-computer-name">Waiting...</div>
        </div>
    </div>

    <div class="result">
        <div class="result-title" id="rps-result">MAKE YOUR MOVE</div>
        <div class="result-description" id="rps-description">
            Choose your weapon to begin.
        </div>
    </div>

    <div class="choices-title">CHOOSE YOUR WEAPON</div>

    <div class="choices">
        <button class="choice" data-choice="Rock">
            <span class="choice-emoji">✊</span>
            <span class="choice-name">ROCK</span>
        </button>

        <button class="choice" data-choice="Paper">
            <span class="choice-emoji">✋</span>
            <span class="choice-name">PAPER</span>
        </button>

        <button class="choice" data-choice="Scissors">
            <span class="choice-emoji">✌️</span>
            <span class="choice-name">SCISSORS</span>
        </button>
    </div>

    <div class="bottom">
        <div class="streak">
            🔥 Current streak: <strong id="rps-streak">0</strong>
            &nbsp;|&nbsp;
            Best: <strong id="rps-best">0</strong>
        </div>

        <button class="reset" id="rps-reset">↻ RESET GAME</button>
    </div>

    <div class="history">
        <div class="history-heading">
            <span>RECENT MATCHES</span>
            <span id="rps-history-count">0 MATCHES</span>
        </div>

        <div class="history-list" id="rps-history">
            <div class="empty">Your matches will appear here.</div>
        </div>
    </div>

    <div class="footer">ROCK PAPER SCISSORS • ARCADE EDITION</div>

</div>
</div>

<script>
(function() {
    const game = document.getElementById("rps-game");

    const choices = {
        Rock: { emoji: "✊", beats: "Scissors" },
        Paper: { emoji: "✋", beats: "Rock" },
        Scissors: { emoji: "✌️", beats: "Paper" }
    };

    let stats = {
        player: 0,
        computer: 0,
        wins: 0,
        losses: 0,
        draws: 0,
        rounds: 0,
        streak: 0,
        best: 0
    };

    let history = [];
    let busy = false;
    let animationTimer = null;

    const $ = id => document.getElementById("rps-" + id);

    function updateStats() {
        $("player-score").textContent = stats.player;
        $("computer-score").textContent = stats.computer;
        $("wins").textContent = stats.wins;
        $("losses").textContent = stats.losses;
        $("draws").textContent = stats.draws;
        $("rounds").textContent = stats.rounds;
        $("streak").textContent = stats.streak;
        $("best").textContent = stats.best;
    }

    function showResult(text, color, description) {
        $("result").textContent = text;
        $("result").style.color = color;
        $("description").textContent = description;

        $("result").animate([
            { transform: "scale(.8)", opacity: .4 },
            { transform: "scale(1.08)", opacity: 1 },
            { transform: "scale(1)", opacity: 1 }
        ], {
            duration: 350,
            easing: "ease-out"
        });
    }

    function play(playerChoice) {
        if (busy) return;

        busy = true;

        const buttons = game.querySelectorAll(".choice");
        buttons.forEach(button => button.disabled = true);

        const computerChoice =
            Object.keys(choices)[Math.floor(Math.random() * 3)];

        $("player-emoji").textContent = choices[playerChoice].emoji;
        $("player-name").textContent = playerChoice;

        $("computer-emoji").textContent = "❔";
        $("computer-name").textContent = "Thinking...";

        $("player-card").classList.remove("winner");
        $("computer-card").classList.remove("winner");

        showResult("THINKING...", "#22d3ee", "The computer is choosing its move.");

        let count = 0;

        animationTimer = setInterval(() => {
            const randomChoice =
                Object.keys(choices)[Math.floor(Math.random() * 3)];

            $("computer-emoji").textContent = choices[randomChoice].emoji;

            count++;

            if (count >= 8) {
                clearInterval(animationTimer);
                animationTimer = null;

                $("computer-emoji").textContent =
                    choices[computerChoice].emoji;

                $("computer-name").textContent = computerChoice;

                $("computer-emoji").classList.remove("reveal");

                void $("computer-emoji").offsetWidth;

                $("computer-emoji").classList.add("reveal");

                finishRound(playerChoice, computerChoice);
            }
        }, 100);
    }

    function finishRound(player, computer) {
        stats.rounds++;

        let result;

        if (player === computer) {
            result = "Draw";
            stats.draws++;
            stats.streak = 0;

            showResult(
                "IT'S A DRAW!",
                "#fbbf24",
                "Both players chose " + player + "."
            );

        } else if (choices[player].beats === computer) {
            result = "Win";
            stats.wins++;
            stats.player++;
            stats.streak++;

            stats.best = Math.max(stats.best, stats.streak);

            $("player-card").classList.add("winner");

            showResult(
                "YOU WIN!",
                "#34d399",
                player + " beats " + computer + "!"
            );

        } else {
            result = "Lose";
            stats.losses++;
            stats.computer++;
            stats.streak = 0;

            $("computer-card").classList.add("winner");

            showResult(
                "YOU LOSE!",
                "#fb7185",
                computer + " beats " + player + "!"
            );
        }

        updateStats();

        history.unshift({
            player: player,
            computer: computer,
            result: result,
            round: stats.rounds
        });

        if (history.length > 5) history.pop();

        renderHistory();

        busy = false;

        game.querySelectorAll(".choice").forEach(button => {
            button.disabled = false;
        });
    }

    function renderHistory() {
        const container = $("history");

        $("history-count").textContent =
            stats.rounds + (stats.rounds === 1 ? " MATCH" : " MATCHES");

        if (history.length === 0) {
            container.innerHTML =
                '<div class="empty">Your matches will appear here.</div>';
            return;
        }

        container.innerHTML = history.map(item => {
            let color = "#fbbf24";

            if (item.result === "Win") color = "#34d399";
            if (item.result === "Lose") color = "#fb7185";

            return `
                <div class="history-item">
                    <span>
                        <span style="color:#85859f">#${item.round}</span>
                        &nbsp;
                        ${choices[item.player].emoji}
                        ${item.player}
                        <span style="color:#55556d">vs</span>
                        ${choices[item.computer].emoji}
                        ${item.computer}
                    </span>

                    <span class="history-result" style="color:${color}">
                        ${item.result.toUpperCase()}
                    </span>
                </div>
            `;
        }).join("");
    }

    function resetGame() {
        if (busy) {
            clearInterval(animationTimer);
            animationTimer = null;
            busy = false;
        }

        stats = {
            player: 0,
            computer: 0,
            wins: 0,
            losses: 0,
            draws: 0,
            rounds: 0,
            streak: 0,
            best: 0
        };

        history = [];

        $("player-emoji").textContent = "❔";
        $("computer-emoji").textContent = "❔";

        $("player-name").textContent = "Waiting...";
        $("computer-name").textContent = "Waiting...";

        $("player-card").classList.remove("winner");
        $("computer-card").classList.remove("winner");

        showResult(
            "MAKE YOUR MOVE",
            "#f8fafc",
            "Choose your weapon to begin."
        );

        game.querySelectorAll(".choice").forEach(button => {
            button.disabled = false;
        });

        updateStats();
        renderHistory();
    }

    game.querySelectorAll(".choice").forEach(button => {
        button.addEventListener("click", () => {
            play(button.dataset.choice);
        });
    });

    $("reset").addEventListener("click", resetGame);

    updateStats();
    renderHistory();
})();
</script>

</body>
</html>
"""))