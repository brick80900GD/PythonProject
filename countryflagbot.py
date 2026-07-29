import discord,random,os,json
from discord.ext import commands
from openai import AsyncOpenAI
from dotenv import load_dotenv
load_dotenv()
TOKEN=os.getenv("DISCORD_TOKEN")
ai_client=AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
intents=discord.Intents.default()
intents.message_content=True
bot=commands.Bot(command_prefix="!",intents=intents)
flags={"Afghanistan": "🇦🇫", "Aland Islands": "🇦🇽", "Albania": "🇦🇱", "Algeria": "🇩🇿",
    "American Samoa": "🇦🇸", "Andorra": "🇦🇩", "Angola": "🇦🇴", "Anguilla": "🇦🇮",
    "Antarctica": "🇦🇶", "Antigua and Barbuda": "🇦🇬", "Argentina": "🇦🇷", "Armenia": "🇦🇲",
    "Aruba": "🇦🇼", "Australia": "🇦🇺", "Austria": "🇦🇹", "Azerbaijan": "🇦🇿",
    "Bahamas": "🇧🇸", "Bahrain": "🇧🇭", "Bangladesh": "🇧🇩", "Barbados": "🇧🇧",
    "Belarus": "🇧🇾", "Belgium": "🇧🇪", "Belize": "🇧🇿", "Benin": "🇧🇯",
    "Bermuda": "🇧🇲", "Bhutan": "🇧🇹", "Bolivia": "🇧🇴", "Caribbean Netherlands": "🇧🇶",
    "Bosnia and Herzegovina": "🇧🇦", "Botswana": "🇧🇼", "Bouvet Island": "🇧🇻", "Brazil": "🇧🇷",
    "British Indian Ocean Territory": "🇮🇴", "Brunei": "🇧🇳", "Bulgaria": "🇧🇬", "Burkina Faso": "🇧🇫",
    "Burundi": "🇧🇮", "Cape Verde": "🇨🇻", "Cambodia": "🇰🇭", "Cameroon": "🇨🇲",
    "Canada": "🇨🇦", "Cayman Islands": "🇰🇾", "CAR": "🇨🇫", "Chad": "🇹🇩",
    "Chile": "🇨🇱", "China": "🇨🇳", "Christmas Island": "🇨🇽", "Cocos Islands": "🇨🇨",
    "Colombia": "🇨🇴", "Comoros": "🇰🇲", "Congo": "🇨🇬", "DRC": "🇨🇩",
    "Cook Islands": "🇨🇰", "Costa Rica": "🇨🇷", "Ivory Coast": "🇨🇮", "Croatia": "🇭🇷",
    "Cuba": "🇨🇺", "Curaçao": "🇨🇼", "Cyprus": "🇨🇾", "Czechia": "🇨🇿",
    "Denmark": "🇩🇰", "Djibouti": "🇩🇯", "Dominica": "🇩🇲", "Dominican Republic": "🇩🇴",
    "Ecuador": "🇪🇨", "Egypt": "🇪🇬", "El Salvador": "🇸🇻", "Equatorial Guinea": "🇬🇶",
    "Eritrea": "🇪🇷", "Estonia": "🇪🇪", "Eswatini": "🇸🇿", "Ethiopia": "🇪🇹",
    "Falkland Islands (Malvinas)": "🇫🇰", "Faroe Islands": "🇫🇴", "Fiji": "🇫🇯", "Finland": "🇫🇮",
    "France": "🇫🇷", "French Guiana": "🇬🇫", "French Polynesia": "🇵🇫", "French Southern Territories": "🇹🇫",
    "Gabon": "🇬🇦", "Gambia": "🇬🇲", "Georgia": "🇬🇪", "Germany": "🇩🇪",
    "Ghana": "🇬🇭", "Gibraltar": "🇬🇮", "Greece": "🇬🇷", "Greenland": "🇬🇱",
    "Grenada": "🇬🇩", "Guadeloupe": "🇬🇵", "Guam": "🇬🇺", "Guatemala": "🇬🇹",
    "Guernsey": "🇬🇬", "Guinea": "🇬🇳", "Guinea-Bissau": "🇬🇼", "Guyana": "🇬🇾",
    "Haiti": "🇭🇹", "Heard Island and McDonald Islands": "🇭🇲", "Holy See": "🇻🇦", "Honduras": "🇭🇳",
    "Hong Kong": "🇭🇰", "Hungary": "🇭🇺", "Iceland": "🇮🇸", "India": "🇮🇳",
    "Indonesia": "🇮🇩", "Iran": "🇮🇷", "Iraq": "🇮🇶", "Ireland": "🇮🇪",
    "Isle of Man": "🇮🇲", "Israel": "🇮🇱", "Italy": "🇮🇹", "Jamaica": "🇯🇲",
    "Japan": "🇯🇵", "Jersey": "🇯🇪", "Jordan": "🇯🇴", "Kazakhstan": "🇰🇿",
    "Kenya": "🇰🇪", "Kiribati": "🇰🇮", "Korea, Democratic People's Republic of": "🇰🇵", "Korea, Republic of": "🇰🇷",
    "Kuwait": "🇰🇼", "Kyrgyzstan": "🇰🇬", "Lao People's Democratic Republic": "🇱🇦", "Latvia": "🇱🇻",
    "Lebanon": "🇱🇧", "Lesotho": "🇱🇸", "Liberia": "🇱🇷", "Libya": "🇱🇾",
    "Liechtenstein": "🇱🇮", "Lithuania": "🇱🇹", "Luxembourg": "🇱🇺", "Macao": "🇲🇴",
    "North Macedonia": "🇲🇰", "Madagascar": "🇲🇬", "Malawi": "🇲🇼", "Malaysia": "🇲🇾",
    "Maldives": "🇲🇻", "Mali": "🇲🇱", "Malta": "🇲🇹", "Marshall Islands": "🇲🇭",
    "Martinique": "🇲🇶", "Mauritania": "🇲🇷", "Mauritius": "🇲🇺", "Mayotte": "🇾🇹",
    "Mexico": "🇲🇽", "Micronesia": "🇫🇲", "Moldova": "🇲🇩", "Monaco": "🇲🇨",
    "Mongolia": "🇲🇳", "Montenegro": "🇲🇪", "Montserrat": "🇲🇸", "Morocco": "🇲🇦",
    "Mozambique": "🇲🇿", "Myanmar": "🇲🇲", "Namibia": "🇳🇦", "Nauru": "🇳🇷",
    "Nepal": "🇳🇵", "Netherlands": "🇳🇱", "New Caledonia": "🇳🇨", "New Zealand": "🇳🇿",
    "Nicaragua": "🇳🇮", "Niger": "🇳🇪", "Nigeria": "🇳🇬", "Niue": "🇳🇺",
    "Norfolk Island": "🇳🇫", "Northern Mariana Islands": "🇲🇵", "Norway": "🇳🇴", "Oman": "🇴🇲",
    "Pakistan": "🇵🇰", "Palau": "🇵🇼", "Palestine": "🇵🇸", "Panama": "🇵🇦",
    "Papua New Guinea": "🇵🇬", "Paraguay": "🇵🇾", "Peru": "🇵🇪", "Philippines": "🇵🇭",
    "Pitcairn": "🇵🇳", "Poland": "🇵🇱", "Portugal": "🇵🇹", "Puerto Rico": "🇵🇷",
    "Qatar": "🇶🇦", "Reunion": "🇷🇪", "Romania": "🇷🇴", "Russian Federation": "🇷🇺",
    "Rwanda": "🇷🇼", "Saint Barthelemy": "🇧🇱", "Saint Helena, Ascension and Tristan da Cunha": "🇸🇭", "Saint Kitts and Nevis": "🇰🇳",
    "Saint Lucia": "🇱🇨", "Saint Martin (French part)": "🇲🇫", "Saint Pierre and Miquelon": "🇵🇲", "Saint Vincent and the Grenadines": "🇻🇨",
    "Samoa": "🇼🇸", "San Marino": "🇸🇲", "Sao Tome and Principe": "🇸🇹", "Saudi Arabia": "🇸🇦",
    "Senegal": "🇸🇳", "Serbia": "🇷🇸", "Seychelles": "🇸🇨", "Sierra Leone": "🇸🇱",
    "Singapore": "🇸🇬", "Sint Maarten (Dutch part)": "🇸🇽", "Slovakia": "🇸🇰", "Slovenia": "🇸🇮",
    "Solomon Islands": "🇸🇧", "Somalia": "🇸🇴", "South Africa": "🇿🇦", "South Georgia and the South Sandwich Islands": "🇬🇸",
    "South Sudan": "🇸🇸", "Spain": "🇪🇸", "Sri Lanka": "🇱🇰", "Sudan": "🇸🇩",
    "Suriname": "🇸🇷", "Svalbard and Jan Mayen": "🇸🇯", "Sweden": "🇸🇪", "Switzerland": "🇨🇭",
    "Syrian Arab Republic": "🇸🇾", "Taiwan": "🇹🇼", "Tajikistan": "🇹🇯", "Tanzania, United Republic of": "🇹🇿",
    "Thailand": "🇹🇭", "Timor-Leste": "🇹🇱", "Togo": "🇹🇬", "Tokelau": "🇹🇰",
    "Tonga": "🇹🇴", "Trinidad and Tobago": "🇹🇹", "Tunisia": "🇹🇳", "Turkey": "🇹🇷",
    "Turkmenistan": "🇹🇲", "Turks and Caicos Islands": "🇹🇨", "Tuvalu": "🇹🇻", "Uganda": "🇺🇬",
    "Ukraine": "🇺🇦", "United Arab Emirates": "🇦🇪", "United Kingdom": "🇬🇧", "United States Minor Outlying Islands": "🇺🇲",
    "United States of America": "🇺🇸", "Uruguay": "🇺🇾", "Uzbekistan": "🇺🇿", "Vanuatu": "🇻🇺",
    "Venezuela": "🇻🇪", "Viet Nam": "🇻🇳", "Virgin Islands, British": "🇻🇬", "Virgin Islands, U.S.": "🇺🇻🇮🇮",
    "Wallis and Futuna": "🇼🇫", "Western Sahara": "🇪🇭", "Yemen": "🇾🇪", "Zambia": "🇿🇲",
    "Zimbabwe": "🇿🇼"}
games={}
scores={}
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
@bot.command()
async def flag(ctx):
    if not flags:
        await ctx.send("No flags loaded.")
        return
    country=random.choice(list(flags))
    games[ctx.author.id]={"answer":country}
    await ctx.send(f"🌎 **Guess the country/Territory!**\n\n{flags[country]}\n\nType your answer!")
@bot.event
async def on_message(message):
    if message.author.bot:return
    if message.author.id in games:
        guess=message.content.strip().lower()
        answer=games[message.author.id]["answer"].lower()
        if guess==answer:
            scores[message.author.id]=scores.get(message.author.id,0)+1
            await message.channel.send(f"✅ Correct!\n🔥 Streak: {scores[message.author.id]}\n\nType `!flag` for another one!")
            del games[message.author.id]
        elif guess in ["quit", "stop"]:
            country = games[message.author.id]["answer"]
            await message.channel.send(
                f"🛑 Game stopped.\nThe flag was: {country} {flags[country]}\n🔥 Best streak: {scores.get(message.author.id, 0)}")
            del games[message.author.id]
        else:
            await message.channel.send("❌ Wrong! Try again or type `quit`.")
    await bot.process_commands(message)
@bot.command()
async def hint(ctx):
    if ctx.author.id not in games:
        await ctx.send("Start a game with `!flag` first.")
        return
    country=games[ctx.author.id]["answer"]
    try:
        response=await ai_client.chat.completions.create(model="gpt-5-mini",messages=[{"role":"system","content":"Give a short geography hint without revealing the country name."},{"role":"user","content":f"Give a hint for {country}."}])
        await ctx.send("💡 "+response.choices[0].message.content)
    except Exception as e:
        await ctx.send(f"AI error: {e}")
        print(e)
@bot.command()
async def score(ctx):
    await ctx.send(f"🔥 Current streak: {scores.get(ctx.author.id,0)}")
bot.run(TOKEN)