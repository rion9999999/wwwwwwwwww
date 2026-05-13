import streamlit as st
import random
import pandas as pd
import time

# =========================================================
# WORLD CUP ULTIMATE EDITION
# =========================================================

st.set_page_config(
    page_title="WORLD CUP ULTIMATE",
    layout="wide"
)

# =========================================================
# デザイン
# =========================================================

st.markdown("""
<style>

.main {
    background-color: #0f172a;
    color: white;
}

h1,h2,h3,h4 {
    color: white;
}

.stButton>button {
    width: 100%;
    height: 60px;
    font-size: 22px;
    border-radius: 15px;
    background: linear-gradient(90deg,#2563eb,#7c3aed);
    color: white;
    border: none;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# タイトル
# =========================================================

st.title("🏆 WORLD CUP ULTIMATE EDITION")
st.subheader("超進化キャリアモード")

# =========================================================
# 国
# =========================================================

countries = [
    "Japan","Argentina","France","Brazil",
    "England","Spain","Germany","Portugal",
    "Italy","Netherlands","Belgium","Croatia",
    "USA","Mexico","Morocco","Korea",
    "Uruguay","Colombia","Chile","Peru",
    "Denmark","Sweden","Norway","Poland",
    "Turkey","Switzerland","Austria","Serbia",
    "Nigeria","Egypt","Cameroon","Ghana",
    "Canada","Australia","Iran","Saudi",
    "Qatar","China","Thailand","Vietnam",
    "Indonesia","India","Pakistan","Iraq",
    "Ukraine","Greece","Czech","Hungary",
    "Scotland","Wales","Ireland","Finland",
    "Algeria","Tunisia","Senegal","Mali",
    "SouthAfrica","Ecuador","Bolivia","Paraguay",
    "Venezuela","CostaRica","Panama","Jamaica"
]

# =========================================================
# 初期化
# =========================================================

if "players" not in st.session_state:

    st.session_state.players = {}

    for country in countries:

        squad = []

        for i in range(23):

            player = {
                "name": f"{country}_{i+1}",
                "power": random.randint(60,95),
                "age": random.randint(17,35),
                "potential": random.randint(70,99),
                "stamina": random.randint(60,100),
                "morale": random.randint(50,100),
                "injury": False,
                "goals": 0
            }

            squad.append(player)

        st.session_state.players[country] = squad

players = st.session_state.players

# =========================================================
# セーブデータ
# =========================================================

if "money" not in st.session_state:
    st.session_state.money = 1000

if "manager_level" not in st.session_state:
    st.session_state.manager_level = 1

if "fans" not in st.session_state:
    st.session_state.fans = 10000

if "season" not in st.session_state:
    st.session_state.season = 2040

# =========================================================
# チーム力
# =========================================================

def calc_team_power(team):

    total = 0

    for p in players[team]:

        value = p["power"]

        value += p["morale"] * 0.05
        value += p["stamina"] * 0.03

        if p["injury"]:
            value -= 20

        total += value

    return round(total / len(players[team]),1)

# =========================================================
# 若手発掘
# =========================================================

def scout():

    names = [
        "Aoi","Ren","Sora","Yuma",
        "Kaito","Takumi","Haru",
        "Leo","Riku","Minato"
    ]

    rookie = {
        "name": random.choice(names),
        "power": random.randint(55,80),
        "age": random.randint(15,18),
        "potential": random.randint(80,99),
        "stamina": random.randint(70,100),
        "morale": random.randint(60,100),
        "injury": False,
        "goals": 0
    }

    players["Japan"].append(rookie)

    st.session_state.money -= 150

    return rookie

# =========================================================
# 成長
# =========================================================

def grow_players():

    for team in players:

        for p in players[team]:

            if p["age"] <= 24:

                growth = random.randint(0,4)

                if p["power"] < p["potential"]:
                    p["power"] += growth

            elif p["age"] >= 30:

                p["power"] -= random.randint(0,2)

            # スタミナ変化
            p["stamina"] += random.randint(-5,5)

            # モラル変化
            p["morale"] += random.randint(-10,10)

            # 怪我
            if random.random() < 0.03:
                p["injury"] = True

            if random.random() < 0.4:
                p["injury"] = False

            p["power"] = max(50,min(99,p["power"]))
            p["stamina"] = max(40,min(100,p["stamina"]))
            p["morale"] = max(20,min(100,p["morale"]))

            p["age"] += 1

# =========================================================
# 移籍
# =========================================================

def transfer_market():

    news = []

    all_teams = list(players.keys())

    for _ in range(30):

        from_team = random.choice(all_teams)
        to_team = random.choice(all_teams)

        if from_team != to_team:

            player = random.choice(players[from_team])

            players[from_team].remove(player)
            players[to_team].append(player)

            fee = random.randint(20,200)

            news.append(
                f"💰 {player['name']} "
                f"{from_team} → {to_team} "
                f"${fee}M"
            )

    return news

# =========================================================
# 天候
# =========================================================

weather_types = [
    "☀️ 晴れ",
    "🌧️ 雨",
    "⛈️ 雷雨",
    "❄️ 雪",
    "💨 強風"
]

# =========================================================
# 試合
# =========================================================

def simulate_match(team1,team2):

    power1 = calc_team_power(team1)
    power2 = calc_team_power(team2)

    weather = random.choice(weather_types)

    # ホーム補正
    if random.random() < 0.5:
        power1 += 5

    # 超ランダム
    power1 += random.randint(-10,10)
    power2 += random.randint(-10,10)

    diff = power1 - power2

    goal1 = max(0,int(random.gauss(2 + diff*0.05,1.8)))
    goal2 = max(0,int(random.gauss(2 - diff*0.05,1.8)))

    return goal1,goal2,weather

# =========================================================
# 実況
# =========================================================

def commentary(team1,team2,g1,g2,weather):

    st.write(f"# {team1} VS {team2}")
    st.info(f"天候 : {weather}")

    events = [

        "⚽ カウンター発動！",
        "🔥 超攻撃モード！",
        "🛡️ 全員守備！",
        "🎯 ロングシュート！",
        "⚡ ドリブル突破！",
        "💥 激しいタックル！",
        "📣 サポーター大歓声！",
        "😱 スーパーセーブ！",
        "🧠 戦術変更！",
        "🚑 選手負傷！",
        "🟥 危険タックル！",
        "👑 エース覚醒！",
        "💣 ミドル炸裂！",
        "🥶 緊張感MAX..."
    ]

    home_score = 0
    away_score = 0

    for minute in range(1,91):

        if random.random() < 0.12:

            event = random.choice(events)

            st.write(f"{minute}分 : {event}")

            # ゴールイベント
            if random.random() < 0.25:

                if random.random() < 0.5:

                    home_score += 1

                    scorer = random.choice(players[team1])

                    scorer["goals"] += 1

                    st.success(
                        f"⚽ GOAL!! {team1} "
                        f"{scorer['name']}"
                    )

                else:

                    away_score += 1

                    scorer = random.choice(players[team2])

                    scorer["goals"] += 1

                    st.success(
                        f"⚽ GOAL!! {team2} "
                        f"{scorer['name']}"
                    )

    # 実際スコアに合わせる
    home_score = g1
    away_score = g2

    st.success(
        f"""
        🏆 試合終了

        {team1} {home_score} - {away_score} {team2}
        """
    )

# =========================================================
# グループ
# =========================================================

group_names = [
    "A","B","C","D",
    "E","F","G","H",
    "I","J","K","L",
    "M","N","O","P"
]

groups = {}

index = 0

for g in group_names:

    groups[g] = countries[index:index+4]

    index += 4

# =========================================================
# グループリーグ
# =========================================================

def group_stage(group_teams):

    table = {}

    for t in group_teams:

        table[t] = {
            "Points":0,
            "GF":0,
            "GA":0,
            "GD":0
        }

    logs = []

    for i in range(len(group_teams)):

        for j in range(i+1,len(group_teams)):

            t1 = group_teams[i]
            t2 = group_teams[j]

            g1,g2,weather = simulate_match(t1,t2)

            logs.append([t1,g1,g2,t2,weather])

            table[t1]["GF"] += g1
            table[t1]["GA"] += g2

            table[t2]["GF"] += g2
            table[t2]["GA"] += g1

            if g1 > g2:
                table[t1]["Points"] += 3

            elif g2 > g1:
                table[t2]["Points"] += 3

            else:
                table[t1]["Points"] += 1
                table[t2]["Points"] += 1

    for t in table:

        table[t]["GD"] = (
            table[t]["GF"] - table[t]["GA"]
        )

    ranking = sorted(
        table.items(),
        key=lambda x: (
            x[1]["Points"],
            x[1]["GD"],
            x[1]["GF"]
        ),
        reverse=True
    )

    return ranking,logs

# =========================================================
# ノックアウト
# =========================================================

def knockout(team1,team2):

    g1,g2,weather = simulate_match(team1,team2)

    commentary(team1,team2,g1,g2,weather)

    if g1 > g2:
        return team1

    elif g2 > g1:
        return team2

    else:

        st.warning("⚽ PK戦！！")

        pk1 = random.randint(3,5)
        pk2 = random.randint(3,5)

        while pk1 == pk2:
            pk2 = random.randint(3,5)

        st.error(
            f"PK : {team1} {pk1}-{pk2} {team2}"
        )

        if pk1 > pk2:
            return team1
        else:
            return team2

# =========================================================
# サイドバー
# =========================================================

st.sidebar.header("🎮 MANAGER")

st.sidebar.metric(
    "Season",
    st.session_state.season
)

st.sidebar.metric(
    "Level",
    st.session_state.manager_level
)

st.sidebar.metric(
    "Money",
    f"${st.session_state.money}M"
)

st.sidebar.metric(
    "Fans",
    st.session_state.fans
)

# =========================================================
# 日本代表
# =========================================================

st.header("🇯🇵 JAPAN SQUAD")

japan_df = pd.DataFrame(players["Japan"])

st.dataframe(japan_df)

# =========================================================
# 若手発掘
# =========================================================

if st.button("🔍 若手発掘"):

    if st.session_state.money >= 150:

        rookie = scout()

        st.success(
            f"""
            🌟 超新星発見！！

            名前 : {rookie['name']}
            能力 : {rookie['power']}
            将来性 : {rookie['potential']}
            """
        )

# =========================================================
# シーズン進行
# =========================================================

if st.button("📅 シーズン進行"):

    grow_players()

    news = transfer_market()

    st.session_state.season += 1
    st.session_state.manager_level += 1
    st.session_state.money += 500
    st.session_state.fans += random.randint(1000,10000)

    st.success("✨ シーズン終了！")

    st.header("📰 TRANSFER NEWS")

    for n in news[:15]:
        st.write(n)

# =========================================================
# ワールドカップ
# =========================================================

if st.button("🏆 WORLD CUP START"):

    qualified = []

    st.header("🌍 GROUP STAGE")

    for g in groups:

        st.subheader(f"GROUP {g}")

        ranking,logs = group_stage(groups[g])

        for m in logs:

            commentary(
                m[0],
                m[3],
                m[1],
                m[2],
                m[4]
            )

        df = pd.DataFrame(
            [r[1] for r in ranking],
            index=[r[0] for r in ranking]
        )

        st.dataframe(df)

        qualified.append(ranking[0][0])
        qualified.append(ranking[1][0])

    # ベスト32
    st.header("🔥 ROUND OF 32")

    round16 = []

    for i in range(0,len(qualified),2):

        winner = knockout(
            qualified[i],
            qualified[i+1]
        )

        round16.append(winner)

    # ベスト16
    st.header("⚔️ ROUND OF 16")

    quarter = []

    for i in range(0,len(round16),2):

        winner = knockout(
            round16[i],
            round16[i+1]
        )

        quarter.append(winner)

    # 準々決勝
    st.header("💥 QUARTER FINAL")

    semi = []

    for i in range(0,len(quarter),2):

        winner = knockout(
            quarter[i],
            quarter[i+1]
        )

        semi.append(winner)

    # 準決勝
    st.header("🔥 SEMI FINAL")

    finalists = []

    for i in range(0,len(semi),2):

        winner = knockout(
            semi[i],
            semi[i+1]
        )

        finalists.append(winner)

    # 決勝
    st.header("🏆 FINAL")

    champion = knockout(
        finalists[0],
        finalists[1]
    )

    st.balloons()

    st.success(
        f"🏆 WORLD CHAMPION : {champion}"
    )

    if champion == "Japan":

        st.session_state.money += 3000
        st.session_state.fans += 500000

        st.success(
            "🎉 日本優勝！！"
        )

# =========================================================
# ランキング
# =========================================================

st.header("🌎 WORLD RANKING")

ranking = []

for team in countries:

    ranking.append({
        "Team":team,
        "Power":calc_team_power(team)
    })

ranking_df = pd.DataFrame(ranking)

ranking_df = ranking_df.sort_values(
    "Power",
    ascending=False
)

st.dataframe(ranking_df)

# =========================================================
# 得点ランキング
# =========================================================

st.header("⚽ TOP SCORERS")

scorers = []

for team in countries:

    for p in players[team]:

        scorers.append({
            "Player":p["name"],
            "Goals":p["goals"],
            "Team":team
        })

score_df = pd.DataFrame(scorers)

score_df = score_df.sort_values(
    "Goals",
    ascending=False
)

st.dataframe(score_df.head(20))
