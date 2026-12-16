# userbot_clone.py — Full Fixed Script

from telethon import events, Button
from telethon.tl.functions.channels import EditBannedRequest, EditAdminRequest
from telethon.tl.types import ChatBannedRights, ChatAdminRights
import asyncio
import time
import random
from datetime import datetime
import json
import os

AUTHORIZED_FILE = "authorized_users.json"
WELCOME_FILE = "clone_welcomes.json"
CHATS_FILE = "broadcast_chats.json"
WARNS_FILE = "warns_data.json"
GBAN_FILE = "gban_list.json"
WELCOME_MEDIA_DIR = "welcome_media"
os.makedirs(WELCOME_MEDIA_DIR, exist_ok=True)

RAID_MESSAGES = [
    "𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 ✋ 𝐇𝐀𝐓𝐓𝐇 𝐃𝐀𝐋𝐊𝐄 👶 𝐁𝐀𝐂𝐂𝐇𝐄 𝐍𝐈𝐊𝐀𝐋 𝐃𝐔𝐍𝐆𝐀 😍",
    "𝐆𝐀𝐋𝐈 𝐆𝐀𝐋𝐈 𝐌𝐄 𝐑𝐄𝐇𝐓𝐀 𝐇𝐄 𝐒𝐀𝐍𝐃 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀𝐊𝐎 𝐂𝐇𝐎𝐃 𝐃𝐀𝐋𝐀 𝐎𝐑 𝐁𝐀𝐍𝐀 𝐃𝐈𝐀 𝐑𝐀𝐍𝐃 🤤🤣",
    "𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐀 𝐁𝐇𝐎𝐒𝐃𝐀 𝐌𝐄 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀 𝐑𝐀𝐍𝐃𝐈 𝐊𝐄 𝐁𝐀𝐂𝐇𝐇𝐄",
    "𝐁𝐄𝐇𝐄𝐍 𝐊𝐄 𝐋𝐀𝐔𝐃𝐄 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐒𝐔𝐓𝐋𝐈 𝐁𝐎𝐌𝐁 𝐃𝐀𝐀𝐋 𝐃𝐔𝐍𝐆𝐀",
    "𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐃𝐄𝐓𝐎𝐋 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀 𝐌𝐀𝐃𝐀𝐑𝐂𝐇𝐎𝐃",
    "𝐑𝐀𝐍𝐃𝐈 𝐊𝐄 𝐁𝐀𝐂𝐇𝐇𝐄 𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐀𝐀𝐑𝐔𝐍𝐆𝐀",
    "𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐎 𝐂𝐇𝐎𝐃 𝐂𝐇𝐎𝐃 𝐊𝐄 𝐑𝐀𝐍𝐃 𝐁𝐀𝐍𝐀 𝐃𝐈𝐘𝐀",
    "𝐋𝐔𝐍𝐃 𝐊𝐄 𝐁𝐀𝐀𝐋 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐌𝐔𝐓𝐇 𝐌𝐀𝐀𝐑𝐔𝐍𝐆𝐀",
    "𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐇𝐈𝐋𝐀𝐔𝐍𝐆𝐀",
    "𝐌𝐀𝐃𝐀𝐑𝐂𝐇𝐎𝐃 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐀 𝐁𝐇𝐎𝐒𝐃𝐀 𝐅𝐀𝐀𝐃 𝐃𝐔𝐍𝐆𝐀",
    "𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐇𝐀𝐀𝐓𝐇 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐁𝐀𝐂𝐂𝐇𝐄 𝐍𝐈𝐊𝐀𝐀𝐋𝐔𝐍𝐆𝐀",
    "𝐑𝐀𝐍𝐃𝐈 𝐊𝐄 𝐏𝐈𝐋𝐋𝐄 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐎 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀",
    "𝐁𝐇𝐎𝐒𝐃𝐈𝐊𝐄 𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐀𝐀𝐑 𝐊𝐄 𝐑𝐀𝐊𝐇𝐔𝐍𝐆𝐀",
    "𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐀 𝐁𝐇𝐎𝐒𝐃𝐀 𝐂𝐇𝐎𝐃 𝐊𝐄 𝐋𝐀𝐀𝐋 𝐊𝐀𝐑 𝐃𝐔𝐍𝐆𝐀",
    "𝐂𝐇𝐔𝐓𝐈𝐘𝐄 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋𝐔𝐍𝐆𝐀",
    "𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐇𝐀𝐓𝐇𝐎𝐃𝐀 𝐌𝐀𝐀𝐑𝐔𝐍𝐆𝐀 𝐑𝐀𝐍𝐃𝐈 𝐊𝐄 𝐁𝐀𝐂𝐇𝐇𝐄",
    "𝐁𝐄𝐇𝐄𝐍𝐂𝐇𝐎𝐃 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐎 𝐊𝐇𝐔𝐋𝐄 𝐁𝐀𝐉𝐀𝐀𝐑 𝐌𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀",
    "𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐀 𝐁𝐇𝐎𝐒𝐃𝐀 𝐅𝐀𝐀𝐃 𝐊𝐄 𝐑𝐀𝐊𝐇 𝐃𝐔𝐍𝐆𝐀",
    "𝐌𝐀𝐃𝐀𝐑𝐂𝐇𝐎𝐃 𝐓𝐄𝐑𝐈 𝐆𝐀𝐀𝐍𝐃 𝐌𝐄 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀",
    "𝐑𝐀𝐍𝐃𝐈 𝐊𝐄 𝐀𝐔𝐋𝐀𝐃 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐀𝐀𝐑𝐔𝐍𝐆𝐀",
]

SHAYARI_MESSAGES = [
    "💕 **𝐓𝐞𝐫𝐢 𝐚𝐚𝐧𝐤𝐡𝐨𝐧 𝐦𝐞 𝐝𝐮𝐛 𝐣𝐚𝐧𝐚 𝐜𝐡𝐚𝐡𝐭𝐚 𝐡𝐮𝐧,**\n**𝐉𝐚𝐢𝐬𝐞 𝐬𝐚𝐦𝐮𝐧𝐝𝐚𝐫 𝐦𝐞 𝐥𝐞𝐡𝐫𝐞𝐧 𝐝𝐮𝐛𝐭𝐢 𝐡𝐚𝐢𝐧.** 🌸",
    "❤️ **𝐓𝐮𝐦𝐡𝐚𝐫𝐢 𝐦𝐮𝐬𝐤𝐚𝐧 𝐦𝐞𝐫𝐞 𝐝𝐢𝐥 𝐤𝐚 𝐬𝐮𝐤𝐨𝐨𝐧 𝐡𝐚𝐢,**\n**𝐁𝐢𝐧𝐚 𝐭𝐮𝐦𝐡𝐚𝐫𝐞 𝐲𝐞 𝐝𝐢𝐥 𝐚𝐝𝐡𝐮𝐫𝐚 𝐥𝐚𝐠𝐭𝐚 𝐡𝐚𝐢.** ✨",
    "🌹 **𝐂𝐡𝐚𝐧𝐝 𝐛𝐡𝐢 𝐬𝐡𝐚𝐫𝐦𝐚 𝐣𝐚𝐲𝐞 𝐭𝐞𝐫𝐢 𝐚𝐝𝐚𝐨𝐧 𝐬𝐞,**\n**𝐓𝐮 𝐡𝐚𝐢 𝐰𝐨 𝐧𝐨𝐨𝐫 𝐣𝐨 𝐫𝐚𝐚𝐭𝐨𝐧 𝐤𝐨 𝐫𝐨𝐬𝐡𝐚𝐧 𝐤𝐚𝐫 𝐝𝐞.** 🌙",
    "💖 **𝐓𝐞𝐫𝐞 𝐛𝐢𝐧𝐚 𝐲𝐞 𝐝𝐮𝐧𝐢𝐲𝐚 𝐬𝐮𝐧𝐢 𝐥𝐚𝐠𝐭𝐢 𝐡𝐚𝐢,**\n**𝐓𝐮 𝐚𝐚 𝐣𝐚 𝐭𝐨 𝐡𝐚𝐫 𝐥𝐚𝐦𝐡𝐚 𝐤𝐡𝐮𝐬𝐡𝐢𝐲𝐨𝐧 𝐬𝐞 𝐛𝐡𝐚𝐫 𝐣𝐚𝐲𝐞.** 🦋",
    "🥰 **𝐌𝐨𝐡𝐚𝐛𝐛𝐚𝐭 𝐤𝐢 𝐢𝐧𝐭𝐞𝐡𝐚 𝐭𝐮 𝐡𝐚𝐢 𝐦𝐞𝐫𝐞 𝐥𝐢𝐲𝐞,**\n**𝐓𝐞𝐫𝐞 𝐛𝐚𝐚𝐝 𝐤𝐨𝐢 𝐚𝐮𝐫 𝐧𝐚𝐡𝐢 𝐜𝐡𝐚𝐡𝐢𝐲𝐞.** 💗",
    "💞 **𝐓𝐞𝐫𝐢 𝐲𝐚𝐝𝐨𝐧 𝐦𝐞 𝐤𝐡𝐨𝐲𝐚 𝐫𝐞𝐡𝐭𝐚 𝐡𝐮𝐧 𝐦𝐚𝐢𝐧,**\n**𝐇𝐚𝐫 𝐬𝐚𝐚𝐧𝐬 𝐦𝐞 𝐭𝐞𝐫𝐚 𝐧𝐚𝐦 𝐥𝐞𝐭𝐚 𝐡𝐮𝐧 𝐦𝐚𝐢𝐧.** 🌺",
    "💘 **𝐓𝐮𝐦 𝐦𝐞𝐫𝐞 𝐝𝐢𝐥 𝐤𝐢 𝐝𝐡𝐚𝐝𝐤𝐚𝐧 𝐛𝐚𝐧 𝐠𝐚𝐲𝐞 𝐡𝐨,**\n**𝐀𝐛 𝐛𝐢𝐧𝐚 𝐭𝐮𝐦𝐡𝐚𝐫𝐞 𝐣𝐞𝐞𝐧𝐚 𝐦𝐮𝐬𝐡𝐤𝐢𝐥 𝐡𝐨 𝐠𝐚𝐲𝐚.** 💫",
    "🌷 **𝐀𝐚𝐧𝐤𝐡𝐨𝐧 𝐬𝐞 𝐚𝐚𝐧𝐤𝐡𝐞𝐧 𝐦𝐢𝐥𝐚𝐤𝐞 𝐝𝐞𝐤𝐡𝐨,**\n**𝐊𝐢𝐭𝐧𝐚 𝐩𝐲𝐚𝐫 𝐜𝐡𝐡𝐮𝐩𝐚 𝐡𝐚𝐢 𝐢𝐧𝐦𝐞 𝐭𝐮𝐦𝐡𝐚𝐫𝐞 𝐥𝐢𝐲𝐞.** 🌸",
    "💓 **𝐓𝐞𝐫𝐞 𝐥𝐢𝐲𝐞 𝐝𝐢𝐥 𝐬𝐞 𝐝𝐮𝐚 𝐤𝐚𝐫𝐭𝐚 𝐡𝐮𝐧,**\n**𝐇𝐚𝐫 𝐤𝐡𝐮𝐬𝐡𝐢 𝐭𝐞𝐫𝐞 𝐧𝐚𝐬𝐞𝐞𝐛 𝐦𝐞 𝐚𝐚𝐲𝐞.** 🌈",
    "💗 **𝐓𝐮𝐦𝐡𝐚𝐫𝐚 𝐧𝐚𝐚𝐦 𝐥𝐞𝐭𝐞 𝐡𝐢 𝐦𝐮𝐬𝐤𝐮𝐫𝐚𝐡𝐚𝐭 𝐚𝐚 𝐣𝐚𝐭𝐢 𝐡𝐚𝐢,**\n**𝐘𝐞 𝐦𝐨𝐡𝐚𝐛𝐛𝐚𝐭 𝐤𝐚 𝐚𝐬𝐚𝐫 𝐡𝐚𝐢 𝐦𝐞𝐫𝐞 𝐝𝐢𝐥 𝐩𝐞.** ✨",
    "🌹 **𝐓𝐞𝐫𝐞 𝐢𝐬𝐡𝐪 𝐦𝐞 𝐝𝐢𝐰𝐚𝐧𝐚 𝐡𝐨 𝐠𝐚𝐲𝐚 𝐡𝐮𝐧 𝐦𝐚𝐢𝐧,**\n**𝐀𝐛 𝐤𝐨𝐢 𝐚𝐮𝐫 𝐧𝐚𝐳𝐚𝐫 𝐧𝐚𝐡𝐢 𝐚𝐚𝐭𝐚.** 💕",
    "💖 **𝐉𝐚𝐛 𝐬𝐞 𝐭𝐮𝐦𝐡𝐞 𝐝𝐞𝐤𝐡𝐚 𝐡𝐚𝐢,**\n**𝐓𝐚𝐛 𝐬𝐞 𝐝𝐢𝐥 𝐛𝐬 𝐭𝐮𝐦𝐡𝐞 𝐡𝐢 𝐜𝐡𝐚𝐡𝐭𝐚 𝐡𝐚𝐢.** 🦋",
    "🥰 **𝐓𝐮𝐦𝐡𝐚𝐫𝐢 𝐛𝐚𝐚𝐭𝐞𝐧 𝐲𝐚𝐝 𝐚𝐚𝐭𝐢 𝐡𝐚𝐢𝐧 𝐫𝐚𝐚𝐭 𝐛𝐡𝐚𝐫,**\n**𝐍𝐞𝐞𝐧𝐝 𝐮𝐝 𝐣𝐚𝐭𝐢 𝐡𝐚𝐢 𝐭𝐞𝐫𝐞 𝐤𝐡𝐚𝐲𝐚𝐥𝐨𝐧 𝐦𝐞.** 🌙",
    "💗 **𝐌𝐞𝐫𝐚 𝐝𝐢𝐥 𝐭𝐞𝐫𝐞 𝐧𝐚𝐚𝐦 𝐬𝐞 𝐝𝐡𝐚𝐝𝐤𝐭𝐚 𝐡𝐚𝐢,**\n**𝐘𝐞 𝐩𝐲𝐚𝐫 𝐤𝐚𝐛𝐡𝐢 𝐤𝐡𝐚𝐭𝐚𝐦 𝐧𝐚𝐡𝐢 𝐡𝐨𝐠𝐚.** ✨",
    "💞 **𝐓𝐮 𝐡𝐚𝐢 𝐦𝐞𝐫𝐢 𝐳𝐢𝐧𝐝𝐚𝐠𝐢 𝐤𝐚 𝐬𝐚𝐛𝐬𝐞 𝐡𝐚𝐬𝐞𝐞𝐧 𝐡𝐢𝐬𝐬𝐚,**\n**𝐁𝐢𝐧𝐚 𝐭𝐞𝐫𝐞 𝐤𝐮𝐜𝐡 𝐛𝐡𝐢 𝐚𝐝𝐡𝐮𝐫𝐚 𝐥𝐚𝐠𝐭𝐚 𝐡𝐚𝐢.** 🌸",
]

# Paste your long braid messages here
BRAID_MESSAGES = [
    "**𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐈𝐓𝐍𝐀 𝐁𝐀𝐃𝐀 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋𝐔𝐍𝐆𝐀 𝐊𝐈 𝐖𝐎 𝐂𝐇𝐈𝐋𝐋𝐀𝐓𝐄 𝐂𝐇𝐈𝐋𝐋𝐀𝐓𝐄 𝐇𝐎𝐒𝐇 𝐊𝐇𝐎 𝐃𝐄𝐆𝐈** 😂😂\n"
    "**𝐔𝐒𝐊𝐄 𝐁𝐀𝐀𝐃 𝐔𝐒𝐊𝐈 𝐆𝐀𝐀𝐍𝐃 𝐌𝐄 𝐁𝐇𝐈 𝐒𝐀𝐌𝐀𝐀𝐍 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐃𝐎𝐍𝐎 𝐂𝐇𝐇𝐄𝐃 𝐄𝐊 𝐒𝐀𝐀𝐓𝐇 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀** 🤣🤣\n"
    "**𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐎 𝐁𝐇𝐈 𝐏𝐀𝐀𝐒 𝐁𝐈𝐓𝐇𝐀 𝐊𝐄 𝐃𝐄𝐊𝐇𝐍𝐄 𝐃𝐔𝐍𝐆𝐀 𝐊𝐈 𝐔𝐒𝐊𝐈 𝐌𝐀𝐀 𝐊𝐀𝐈𝐒𝐄 𝐂𝐇𝐔𝐃 𝐑𝐀𝐇𝐈 𝐇𝐀𝐈** 😈\n"
    "**𝐏𝐇𝐈𝐑 𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐁𝐇𝐈 𝐁𝐀𝐀𝐑𝐈 𝐀𝐀𝐘𝐄𝐆𝐈 𝐀𝐔𝐑 𝐃𝐎𝐍𝐎 𝐌𝐀𝐀-𝐁𝐄𝐓𝐈 𝐄𝐊 𝐒𝐀𝐀𝐓𝐇 𝐑𝐀𝐍𝐃𝐈 𝐁𝐀𝐍 𝐉𝐀𝐘𝐄𝐍𝐆𝐈** 💀\n"
    "**𝐓𝐄𝐑𝐀 𝐏𝐔𝐑𝐀 𝐊𝐇𝐀𝐍𝐃𝐀𝐀𝐍 𝐌𝐄𝐑𝐄 𝐋𝐔𝐍𝐃 𝐊𝐀 𝐆𝐔𝐋𝐀𝐀𝐌 𝐁𝐀𝐍 𝐉𝐀𝐘𝐄𝐆𝐀** 🔥🔥\n"
    "**𝐀𝐁 𝐁𝐎𝐋 𝐌𝐀𝐃𝐀𝐑𝐂𝐇𝐎𝐃 𝐊𝐈𝐓𝐍𝐀 𝐌𝐀𝐙𝐀 𝐀𝐀𝐘𝐀** 😂🤣",

    "**𝐒𝐔𝐍 𝐑𝐀𝐍𝐃𝐈 𝐊𝐄 𝐁𝐀𝐂𝐇𝐇𝐄 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐊𝐀 𝐌𝐄𝐑𝐀 𝐏𝐔𝐑𝐀𝐍𝐀 𝐊𝐇𝐀𝐓𝐀 𝐇𝐀𝐈** 😈\n"
    "**𝐌𝐀𝐈𝐍𝐄 𝐔𝐒𝐊𝐎 𝐈𝐓𝐍𝐀 𝐂𝐇𝐎𝐃𝐀 𝐊𝐈 𝐔𝐒𝐊𝐈 𝐂𝐇𝐔𝐓 𝐊𝐀 𝐒𝐊𝐈𝐍 𝐋𝐀𝐀𝐋 𝐇𝐎 𝐆𝐀𝐘𝐀 𝐓𝐇𝐀** 😂\n"
    "**𝐀𝐀𝐉 𝐏𝐇𝐈𝐑 𝐒𝐄 𝐔𝐒𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐔𝐒𝐄 𝐘𝐀𝐀𝐃 𝐃𝐈𝐋𝐀𝐔𝐍𝐆𝐀** 🤣🤣\n"
    "**𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐆𝐀𝐀𝐍𝐃 𝐁𝐇𝐈 𝐔𝐓𝐍𝐈 𝐇𝐈 𝐓𝐈𝐆𝐇𝐓 𝐇𝐀𝐈 𝐉𝐈𝐓𝐍𝐈 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐓𝐇𝐈** 💀\n"
    "**𝐃𝐎𝐍𝐎 𝐊𝐎 𝐄𝐊 𝐒𝐀𝐀𝐓𝐇 𝐍𝐀𝐍𝐆𝐀 𝐊𝐀𝐑 𝐊𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀 𝐀𝐔𝐑 𝐓𝐔𝐉𝐇𝐄 𝐕𝐈𝐃𝐄𝐎 𝐁𝐇𝐄𝐉𝐔𝐍𝐆𝐀** 🔥\n"
    "**𝐏𝐇𝐈𝐑 𝐃𝐄𝐊𝐇𝐍𝐀 𝐊𝐀𝐈𝐒𝐄 𝐑𝐎𝐓𝐀 𝐇𝐀𝐈 𝐓𝐔 𝐌𝐀𝐃𝐀𝐑𝐂𝐇𝐎𝐃** 😂😂",

    "**𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐎 𝐊𝐇𝐔𝐋𝐄 𝐁𝐀𝐉𝐀𝐀𝐑 𝐌𝐄 𝐍𝐀𝐍𝐆𝐀 𝐊𝐀𝐑 𝐊𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀** 😈💀\n"
    "**𝐋𝐎𝐆 𝐃𝐄𝐊𝐇𝐓𝐄 𝐑𝐀𝐇𝐄𝐍𝐆𝐄 𝐀𝐔𝐑 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐌𝐄𝐑𝐄 𝐋𝐔𝐍𝐃 𝐏𝐄 𝐔𝐂𝐇𝐀𝐋𝐓𝐈 𝐑𝐀𝐇𝐄𝐆𝐈** 😂🤣\n"
    "**𝐔𝐒𝐊𝐄 𝐌𝐔𝐇 𝐌𝐄 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐔𝐒𝐞 𝐂𝐇𝐔𝐏 𝐊𝐀𝐑𝐀𝐔𝐍𝐆𝐀** 🔥\n"
    "**𝐏𝐇𝐈𝐑 𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐎 𝐁𝐔𝐋𝐀 𝐊𝐄 𝐊𝐀𝐇𝐔𝐍𝐆𝐀 𝐀𝐀 𝐀𝐏𝐍𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐓𝐀𝐑𝐀𝐇 𝐂𝐇𝐔𝐃𝐖𝐀** 🤣\n"
    "**𝐃𝐎𝐍𝐎 𝐌𝐀𝐀 𝐁𝐄𝐓𝐈 𝐌𝐄𝐑𝐄 𝐋𝐔𝐍𝐃 𝐊𝐈 𝐃𝐀𝐀𝐒𝐈 𝐁𝐀𝐍 𝐉𝐀𝐘𝐄𝐍𝐆𝐈** 💀\n"
    "**𝐓𝐄𝐑𝐀 𝐏𝐔𝐑𝐀 𝐆𝐇𝐀𝐑 𝐌𝐄𝐑𝐀 𝐑𝐀𝐍𝐃𝐈𝐊𝐇𝐀𝐍𝐀 𝐁𝐀𝐍 𝐂𝐇𝐔𝐊𝐀 𝐇𝐀𝐈** 😂🔥",

    "**𝐀𝐁𝐄 𝐋𝐔𝐍𝐃 𝐊𝐄 𝐁𝐀𝐀𝐋 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐒𝐔𝐓𝐋𝐈 𝐁𝐎𝐌𝐁 𝐃𝐀𝐀𝐋 𝐃𝐔𝐍𝐆𝐀** 💣😂\n"
    "**𝐉𝐀𝐁 𝐖𝐎 𝐏𝐇𝐀𝐓𝐄𝐆𝐀 𝐓𝐎 𝐔𝐒𝐊𝐈 𝐂𝐇𝐔𝐓 𝐊𝐄 𝐏𝐀𝐑𝐂𝐇𝐄 𝐔𝐃𝐓𝐄 𝐇𝐔𝐄 𝐍𝐀𝐙𝐀𝐑 𝐀𝐀𝐘𝐄𝐍𝐆𝐄** 🤣💀\n"
    "**𝐔𝐒𝐊𝐄 𝐁𝐀𝐀𝐃 𝐁𝐇𝐈 𝐌𝐀𝐈𝐍 𝐔𝐒𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐂𝐇𝐎𝐃𝐓𝐀 𝐑𝐀𝐇𝐔𝐍𝐆𝐀** 🔥\n"
    "**𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐆𝐀𝐀𝐍𝐃 𝐌𝐄 𝐁𝐇𝐈 𝐖𝐀𝐇𝐈 𝐒𝐀𝐌𝐀𝐀𝐍 𝐃𝐀𝐀𝐋𝐔𝐍𝐆𝐀** 😈\n"
    "**𝐃𝐎𝐍𝐎 𝐊𝐈 𝐂𝐇𝐈𝐊𝐇𝐄𝐍 𝐒𝐔𝐍 𝐊𝐄 𝐌𝐀𝐙𝐀 𝐀𝐀𝐘𝐄𝐆𝐀** 😂😂\n"
    "**𝐁𝐎𝐋 𝐌𝐀𝐃𝐀𝐑𝐂𝐇𝐎𝐃 𝐀𝐁 𝐊𝐘𝐀 𝐊𝐀𝐑𝐄𝐆𝐀** 🤣",

    "**𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐀 𝐁𝐇𝐎𝐒𝐃𝐀 𝐅𝐀𝐀𝐃 𝐊𝐄 𝐔𝐒𝐌𝐄 𝐀𝐏𝐍𝐀 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐃𝐔𝐍𝐆𝐀** 💀🔥\n"
    "**𝐈𝐓𝐍𝐈 𝐓𝐄𝐉𝐈 𝐒𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀 𝐊𝐈 𝐔𝐒𝐊𝐄 𝐀𝐀𝐍𝐒𝐔 𝐍𝐈𝐊𝐀𝐋 𝐉𝐀𝐘𝐄𝐍𝐆𝐄** 😂\n"
    "**𝐏𝐇𝐈𝐑 𝐁𝐇𝐈 𝐍𝐀𝐇𝐈 𝐑𝐔𝐊𝐔𝐍𝐆𝐀 𝐉𝐀𝐁 𝐓𝐀𝐊 𝐖𝐎 𝐁𝐄𝐇𝐎𝐒𝐇 𝐍𝐀𝐇𝐈 𝐇𝐎 𝐉𝐀𝐓𝐈** 🤣\n"
    "**𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐎 𝐁𝐇𝐈 𝐖𝐀𝐇𝐈 𝐇𝐀𝐀𝐋 𝐊𝐀𝐑𝐔𝐍𝐆𝐀** 😈\n"
    "**𝐃𝐎𝐍𝐎 𝐊𝐎 𝐄𝐊 𝐁𝐄𝐃 𝐏𝐄 𝐋𝐈𝐓𝐀 𝐊𝐄 𝐁𝐀𝐀𝐑 𝐁𝐀𝐀𝐑 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀** 🔥💀\n"
    "**𝐓𝐄𝐑𝐀 𝐏𝐔𝐑𝐀 𝐊𝐇𝐀𝐍𝐃𝐀𝐀𝐍 𝐌𝐄𝐑𝐄 𝐍𝐈𝐂𝐇𝐄 𝐀𝐀 𝐂𝐇𝐔𝐊𝐀 𝐇𝐀𝐈** 😂😂",

    "**𝐒𝐔𝐍 𝐁𝐄𝐇𝐄𝐍𝐂𝐇𝐎𝐃 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄𝐑𝐄 𝐋𝐔𝐍𝐃 𝐊𝐈 𝐏𝐔𝐑𝐀𝐍𝐈 𝐆𝐀𝐀𝐃𝐈 𝐇𝐀𝐈** 🚗😂\n"
    "**𝐌𝐀𝐈𝐍 𝐔𝐒𝐌𝐞 𝐑𝐎𝐙 𝐒𝐀𝐖𝐀𝐀𝐑𝐈 𝐊𝐀𝐑𝐓𝐀 𝐇𝐔𝐍** 🤣\n"
    "**𝐀𝐀𝐉 𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐆𝐀𝐀𝐍𝐃 𝐁𝐇𝐈 𝐔𝐒𝐈 𝐆𝐀𝐀𝐃𝐈 𝐌𝐄 𝐁𝐀𝐈𝐓𝐇𝐄𝐆𝐈** 💀\n"
    "**𝐃𝐎𝐍𝐎 𝐊𝐎 𝐂𝐇𝐎𝐃 𝐂𝐇𝐎𝐃 𝐊𝐄 𝐓𝐇𝐀𝐊𝐀 𝐃𝐔𝐍𝐆𝐀** 🔥\n"
    "**𝐏𝐇𝐈𝐑 𝐔𝐍𝐊𝐄 𝐌𝐔𝐇 𝐏𝐄 𝐌𝐔𝐓𝐇 𝐌𝐀𝐀𝐑 𝐊𝐄 𝐂𝐇𝐀𝐋𝐀 𝐉𝐀𝐔𝐍𝐆𝐀** 😈😂\n"
    "**𝐓𝐔 𝐁𝐀𝐒 𝐃𝐄𝐊𝐇𝐓𝐀 𝐑𝐀𝐇 𝐉𝐀𝐈𝐒𝐄 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐀𝐔𝐑 𝐁𝐄𝐇𝐄𝐍 𝐂𝐇𝐔𝐃 𝐑𝐀𝐇𝐈 𝐇𝐀𝐈𝐍** 🤣🤣",

    "**𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐇𝐀𝐀𝐓𝐇 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐁𝐀𝐂𝐂𝐇𝐄 𝐍𝐈𝐊𝐀𝐀𝐋 𝐃𝐔𝐍𝐆𝐀** 👶😂\n"
    "**𝐔𝐒𝐊𝐄 𝐁𝐀𝐀𝐃 𝐔𝐒𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐏𝐇𝐈𝐑 𝐒𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀** 🔥\n"
    "**𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐎 𝐃𝐄𝐊𝐇𝐍𝐄 𝐃𝐔𝐍𝐆𝐀 𝐊𝐈 𝐔𝐒𝐊𝐈 𝐌𝐀𝐀 𝐊𝐀𝐈𝐒𝐄 𝐑𝐀𝐍𝐃𝐈 𝐁𝐀𝐍 𝐑𝐀𝐇𝐈 𝐇𝐀𝐈** 🤣\n"
    "**𝐏𝐇𝐈𝐑 𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐁𝐇𝐈 𝐂𝐇𝐔𝐓 𝐌𝐀𝐀𝐑𝐔𝐍𝐆𝐀** 💀\n"
    "**𝐃𝐎𝐍𝐎 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐄𝐊 𝐉𝐀𝐈𝐒𝐈 𝐇𝐎 𝐉𝐀𝐘𝐄𝐆𝐈 𝐌𝐄𝐑𝐄 𝐋𝐔𝐍𝐃 𝐒𝐄** 😈\n"
    "**𝐀𝐁 𝐁𝐎𝐋 𝐊𝐀𝐇𝐀𝐍 𝐇𝐀𝐈 𝐓𝐄𝐑𝐀 𝐆𝐔𝐑𝐔𝐑 𝐌𝐀𝐃𝐀𝐑𝐂𝐇𝐎𝐃** 😂😂",                                                                 
    "**𝐑𝐀𝐍𝐃𝐈 𝐊𝐄 𝐏𝐈𝐋𝐋𝐄 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐎 𝐌𝐀𝐈𝐍𝐄 𝐈𝐓𝐍𝐀 𝐂𝐇𝐎𝐃𝐀 𝐊𝐈 𝐖𝐎 𝐌𝐄𝐑𝐄 𝐍𝐀𝐀𝐌 𝐒𝐄 𝐇𝐈 𝐆𝐈𝐋𝐈 𝐇𝐎 𝐉𝐀𝐓𝐈 𝐇𝐀𝐈** 💦😂\n"
    "**𝐀𝐀𝐉 𝐏𝐇𝐈𝐑 𝐔𝐒𝐄 𝐁𝐔𝐋𝐀 𝐊𝐄 𝐔𝐒𝐊𝐈 𝐂𝐇𝐔𝐓 𝐊𝐀 𝐏𝐀𝐀𝐍𝐈 𝐍𝐈𝐊𝐀𝐀𝐋𝐔𝐍𝐆𝐀** 🤣\n"
    "**𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐆𝐀𝐀𝐍𝐃 𝐁𝐇𝐈 𝐔𝐒𝐈 𝐓𝐀𝐑𝐀𝐇 𝐆𝐈𝐋𝐈 𝐊𝐀𝐑𝐔𝐍𝐆𝐀** 🔥\n"
    "**𝐃𝐎𝐍𝐎 𝐊𝐎 𝐄𝐊 𝐒𝐀𝐀𝐓𝐇 𝐍𝐀𝐍𝐆𝐀 𝐊𝐀𝐑 𝐊𝐄 𝐂𝐇𝐎𝐃𝐓𝐀 𝐑𝐀𝐇𝐔𝐍𝐆𝐀** 💀😈\n"
    "**𝐓𝐄𝐑𝐀 𝐆𝐇𝐀𝐑 𝐌𝐄𝐑𝐀 𝐑𝐀𝐍𝐃𝐈𝐊𝐇𝐀𝐍𝐀 𝐁𝐀𝐍 𝐂𝐇𝐔𝐊𝐀 𝐇𝐀𝐈** 😂\n"
    "**𝐀𝐁 𝐓𝐔 𝐂𝐔𝐏 𝐑𝐀𝐇 𝐘𝐀 𝐏𝐇𝐈𝐑 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐄 𝐒𝐀𝐀𝐓𝐇 𝐓𝐔𝐉𝐇𝐄 𝐁𝐇𝐈 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀** 🤣🔥",

    "**𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐔𝐒𝐞 𝐇𝐈𝐋𝐀 𝐇𝐈𝐋𝐀 𝐊𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀** 😂💀\n"
    "**𝐔𝐒𝐊𝐈 𝐂𝐇𝐈𝐊𝐇𝐄𝐍 𝐏𝐔𝐑𝐄 𝐌𝐎𝐇𝐀𝐋𝐋𝐄 𝐌𝐄 𝐒𝐔𝐍𝐀𝐈 𝐃𝐄𝐍𝐆𝐈** 🤣\n"
    "**𝐏𝐇𝐈𝐑 𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐎 𝐏𝐀𝐀𝐊𝐀𝐃 𝐊𝐄 𝐔𝐒𝐊𝐈 𝐆𝐀𝐀𝐍𝐃 𝐌𝐀𝐀𝐑𝐔𝐍𝐆𝐀** 🔥\n"
    "**𝐃𝐎𝐍𝐎 𝐊𝐎 𝐓𝐇𝐀𝐊𝐀 𝐃𝐄𝐍𝐄 𝐊𝐄 𝐁𝐀𝐀𝐃 𝐔𝐍𝐊𝐄 𝐌𝐔𝐇 𝐏𝐄 𝐋𝐔𝐍𝐃 𝐑𝐀𝐆𝐀𝐃𝐔𝐍𝐆𝐀** 😈\n"
    "**𝐓𝐄𝐑𝐀 𝐏𝐔𝐑𝐀 𝐅𝐀𝐌𝐈𝐋𝐘 𝐌𝐄𝐑𝐄 𝐋𝐔𝐍𝐃 𝐊𝐀 𝐂𝐇𝐀𝐓𝐍𝐄 𝐖𝐀𝐋𝐀 𝐁𝐀𝐍 𝐉𝐀𝐘𝐄𝐆𝐀** 😂😂\n"
    "**𝐁𝐎𝐋 𝐁𝐄𝐇𝐄𝐍𝐂𝐇𝐎𝐃 𝐀𝐁 𝐊𝐘𝐀 𝐇𝐀𝐀𝐋 𝐇𝐀𝐈** 🤣",
                                                                                                                          "**𝐀𝐁𝐄 𝐂𝐇𝐔𝐓𝐈𝐘𝐄 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐊𝐀 𝐌𝐄𝐑𝐀 𝐋𝐈𝐂𝐄𝐍𝐒𝐄 𝐇𝐀𝐈** 📜😂\n"
    "**𝐉𝐀𝐁 𝐌𝐀𝐑𝐉𝐈 𝐓𝐀𝐁 𝐔𝐒𝐌𝐞 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐒𝐀𝐊𝐓𝐀 𝐇𝐔𝐍** 🔥\n"                                                                     "**𝐀𝐀𝐉 𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐆𝐀𝐀𝐍𝐃 𝐊𝐀 𝐁𝐇𝐈 𝐋𝐈𝐂𝐄𝐍𝐒𝐄 𝐁𝐀𝐍𝐀 𝐃𝐔𝐍𝐆𝐀** 🤣💀\n"                                                        "**𝐃𝐎𝐍𝐎 𝐊𝐎 𝐂𝐇𝐎𝐃 𝐊𝐄 𝐔𝐍𝐊𝐀 𝐈𝐃𝐄𝐀 𝐁𝐃𝐀𝐋 𝐃𝐔𝐍𝐆𝐀** 😈\n"
    "**𝐏𝐇𝐈𝐑 𝐖𝐄 𝐊𝐇𝐔𝐃 𝐌𝐄𝐑𝐄 𝐏𝐀𝐀𝐒 𝐀𝐀𝐘𝐄𝐍𝐆𝐈 𝐂𝐇𝐔𝐃𝐍𝐄 𝐊𝐄 𝐋𝐈𝐘𝐄** 😂\n"
    "**𝐓𝐔 𝐁𝐀𝐒 𝐑𝐎𝐓𝐀 𝐑𝐀𝐇 𝐌𝐀𝐃𝐀𝐑𝐂𝐇𝐎𝐃** 🔥🤣",                                                                             
    "**𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐎 𝐁𝐄𝐃 𝐏𝐄 𝐋𝐈𝐓𝐀 𝐊𝐄 𝐔𝐒𝐊𝐈 𝐓𝐀𝐀𝐍𝐆𝐄𝐍 𝐅𝐀𝐈𝐋𝐀 𝐃𝐔𝐍𝐆𝐀** 😈\n"
    "**𝐏𝐇𝐈𝐑 𝐔𝐒𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐉𝐎𝐑 𝐉𝐎𝐑 𝐒𝐄 𝐏𝐄𝐋𝐔𝐍𝐆𝐀** 😂💀\n"
    "**𝐔𝐒𝐊𝐄 𝐌𝐔𝐇 𝐒𝐄 𝐀𝐀𝐖𝐀𝐀𝐙 𝐍𝐈𝐊𝐀𝐋𝐍𝐀 𝐁𝐀𝐍𝐃 𝐍𝐀𝐇𝐈 𝐇𝐎𝐆𝐀** 🤣\n"
    "**𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐎 𝐁𝐇𝐈 𝐔𝐒𝐈 𝐁𝐄𝐃 𝐏𝐄 𝐁𝐔𝐋𝐀 𝐊𝐄 𝐖𝐀𝐇𝐈 𝐇𝐀𝐀𝐋 𝐊𝐀𝐑𝐔𝐍𝐆𝐀** 🔥\n"
    "**𝐃𝐎𝐍𝐎 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐀𝐔𝐑 𝐆𝐀𝐀𝐍𝐃 𝐄𝐊 𝐒𝐀𝐀𝐓𝐇 𝐌𝐀𝐀𝐑𝐔𝐍𝐆𝐀** 💀\n"
    "**𝐓𝐄𝐑𝐀 𝐆𝐇𝐀𝐑 𝐀𝐁 𝐌𝐄𝐑𝐀 𝐂𝐇𝐔𝐃𝐀𝐈 𝐊𝐀 𝐀𝐃𝐃𝐀 𝐇𝐀𝐈** 😂😂",

    "**𝐒𝐔𝐍 𝐑𝐀𝐍𝐃𝐈 𝐊𝐄 𝐁𝐀𝐂𝐇𝐇𝐄 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐌𝐄𝐑𝐀 𝐋𝐔𝐍𝐃 𝐀𝐁 𝐏𝐀𝐊𝐀 𝐇𝐎 𝐆𝐀𝐘𝐀 𝐇𝐀𝐈** 🔥\n"
    "**𝐖𝐎 𝐌𝐄𝐑𝐄 𝐁𝐈𝐍𝐀 𝐑𝐀𝐇 𝐍𝐀𝐇𝐈 𝐒𝐀𝐊𝐓𝐈** 😂\n"
    "**𝐀𝐀𝐉 𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐎 𝐁𝐇𝐈 𝐔𝐒𝐈 𝐀𝐃𝐃𝐈𝐂𝐓𝐈𝐎𝐍 𝐌𝐄 𝐃𝐀𝐀𝐋𝐔𝐍𝐆𝐀** 🤣💀\n"
    "**𝐃𝐎𝐍𝐎 𝐌𝐀𝐀 𝐁𝐄𝐓𝐈 𝐌𝐄𝐑𝐄 𝐋𝐔𝐍𝐃 𝐊𝐄 𝐏𝐈𝐂𝐇𝐇𝐄 𝐁𝐇𝐀𝐆𝐄𝐍𝐆𝐈** 😈\n"
    "**𝐓𝐔 𝐂𝐔𝐏 𝐂𝐇𝐀𝐏 𝐃𝐄𝐊𝐇𝐓𝐀 𝐑𝐀𝐇** 😂\n"
    "**𝐊𝐘𝐎𝐊𝐈 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐀𝐔𝐑 𝐁𝐄𝐇𝐄𝐍 𝐃𝐎𝐍𝐎 𝐌𝐄𝐑𝐈 𝐑𝐀𝐍𝐃𝐈 𝐇𝐀𝐈𝐍** 🔥🤣",

    "**𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄 𝐈𝐓𝐍𝐀 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋𝐔𝐍𝐆𝐀 𝐊𝐈 𝐔𝐒𝐊𝐀 𝐏𝐄𝐓 𝐏𝐇𝐔𝐋 𝐉𝐀𝐘𝐄𝐆𝐀** 😂💀\n"
    "**𝐏𝐇𝐈𝐑 𝐁𝐇𝐈 𝐍𝐀𝐇𝐈 𝐍𝐈𝐊𝐀𝐋𝐔𝐍𝐆𝐀 𝐉𝐀𝐁 𝐓𝐀𝐊 𝐌𝐄𝐑𝐀 𝐌𝐀𝐍 𝐍𝐀𝐇𝐈 𝐁𝐇𝐀𝐑𝐓𝐀** 🔥\n"
    "**𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐆𝐀𝐀𝐍𝐃 𝐌𝐄 𝐁𝐇𝐈 𝐖𝐀𝐇𝐈 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋𝐔𝐍𝐆𝐀** 🤣\n"
    "**𝐃𝐎𝐍𝐎 𝐊𝐎 𝐄𝐊 𝐒𝐀𝐀𝐓𝐇 𝐂𝐇𝐎𝐃𝐓𝐄 𝐇𝐔𝐄 𝐕𝐈𝐃𝐄𝐎 𝐁𝐀𝐍𝐀𝐔𝐍𝐆𝐀** 😈\n"
    "**𝐀𝐔𝐑 𝐓𝐔𝐉𝐇𝐄 𝐁𝐇𝐄𝐉 𝐃𝐔𝐍𝐆𝐀 𝐉𝐀𝐑𝐔𝐑** 😂😂\n"
    "**𝐁𝐎𝐋 𝐌𝐀𝐃𝐀𝐑𝐂𝐇𝐎𝐃 𝐊𝐀𝐈𝐒𝐀 𝐋𝐀𝐆 𝐑𝐀𝐇𝐀 𝐇𝐀𝐈** 🔥",

    "**𝐀𝐁𝐄 𝐋𝐔𝐍𝐃𝐁𝐀𝐀𝐙 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐊𝐀 𝐌𝐄𝐑𝐀 𝐊𝐇𝐀𝐓𝐀 𝐇𝐀𝐈 𝐏𝐔𝐑𝐀𝐍𝐀** 📖😂\n"
    "**𝐌𝐀𝐈𝐍𝐄 𝐔𝐒𝐊𝐎 𝐂𝐇𝐎𝐃 𝐂𝐇𝐎𝐃 𝐊𝐄 𝐔𝐒𝐊𝐈 𝐂𝐇𝐔𝐓 𝐁𝐀𝐃𝐀 𝐃𝐈𝐘𝐀 𝐇𝐀𝐈** 🤣\n"                              "**𝐀𝐀𝐉 𝐓𝐄𝐑𝐈 𝐁𝐄𝐇𝐄𝐍 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐁𝐇𝐈 𝐁𝐀𝐃𝐀𝐔𝐍𝐆𝐀** 💀🔥\n"
    "**𝐃𝐎𝐍𝐎 𝐊𝐈 𝐂𝐇𝐔𝐓 𝐌𝐄𝐑𝐄 𝐋𝐔𝐍𝐃 𝐊𝐄 𝐀𝐍𝐔𝐒𝐀𝐀𝐑 𝐇𝐎 𝐉𝐀𝐘𝐄𝐆𝐈** 😈\n"
    "**𝐏𝐇𝐈𝐑 𝐔𝐍𝐊𝐎 𝐀𝐔𝐑 𝐊𝐎𝐈 𝐂𝐇𝐎𝐃 𝐍𝐀𝐇𝐈 𝐏𝐀𝐘𝐄𝐆𝐀** 😂\n"                                           "**𝐊𝐘𝐎𝐊𝐈 𝐖𝐄 𝐒𝐈𝐑𝐅 𝐌𝐄𝐑𝐄 𝐋𝐔𝐍𝐃 𝐒𝐄 𝐇𝐈 𝐒𝐀𝐍𝐓𝐔𝐒𝐇𝐓 𝐇𝐎𝐆𝐈** 🔥🤣",

    "**𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐀𝐔𝐑 𝐁𝐄𝐇𝐄𝐍 𝐃𝐎𝐍𝐎 𝐊𝐎 𝐄𝐊 𝐊𝐀𝐌𝐑𝐄 𝐌𝐄 𝐁𝐀𝐍𝐃 𝐊𝐀𝐑 𝐊𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀** 😈💀\n"
    "**𝐔𝐍𝐊𝐈 𝐂𝐇𝐈𝐊𝐇𝐄𝐍 𝐁𝐀𝐇𝐀𝐑 𝐓𝐀𝐊 𝐒𝐔𝐍𝐀𝐈 𝐃𝐄𝐍𝐆𝐈** 😂\n"
    "**𝐌𝐀𝐈𝐍 𝐁𝐀𝐀𝐑 𝐁𝐀𝐀𝐑 𝐔𝐍𝐊𝐈 𝐂𝐇𝐔𝐓 𝐀𝐔𝐑 𝐆𝐀𝐀𝐍𝐃 𝐌𝐀𝐀𝐑𝐓𝐀 𝐑𝐀𝐇𝐔𝐍𝐆𝐀** 🔥🤣\n"
    "**𝐉𝐀𝐁 𝐓𝐇𝐀𝐊 𝐉𝐀𝐔𝐍𝐆𝐀 𝐓𝐎 𝐔𝐍𝐊𝐄 𝐌𝐔𝐇 𝐌𝐄 𝐋𝐔𝐍𝐃 𝐃𝐀𝐀𝐋 𝐊𝐄 𝐒𝐎 𝐉𝐀𝐔𝐍𝐆𝐀** 💀\n"
    "**𝐒𝐔𝐁𝐀𝐇 𝐏𝐇𝐈𝐑 𝐒𝐄 𝐖𝐀𝐇𝐈 𝐒𝐇𝐔𝐑𝐔** 😂\n"
    "**𝐓𝐄𝐑𝐀 𝐏𝐔𝐑𝐀 𝐊𝐇𝐀𝐍𝐃𝐀𝐀𝐍 𝐌𝐄𝐑𝐄 𝐋𝐔𝐍𝐃 𝐊𝐀 𝐆𝐔𝐋𝐀𝐀𝐌 𝐇𝐀𝐈** 🔥😈",
]

ERAID_MESSAGES = [
    "I'll fuck your mom so hard she'll forget your name, you worthless piece of shit 😂",
    "Your sister's pussy is my personal cum dump, tell her to stay wet for me 😈",
    "Come here bitch, I'll stretch both your holes until you can't walk straight 🔥",
    "Your whole family takes turns on my dick, you're just next in line 💀",
    "I'll breed your mom and make you call me daddy, you pathetic cunt 🤣",
    "Suck my dick like your mom does every night, you little bitch 💦",
    "I'll ruin your ass so deep you'll feel me in your throat, slut 😈",
    "Your girlfriend already rides me better than she ever rode you 😂",
    "Get on your knees and open that dirty mouth, cumrag 🔥",
    "I'll fuck the respect out of your bloodline, one hole at a time 💀",
    "Your mom moans my name louder than she ever said yours 🤣",
    "I'll paint your sister's face white and send you the video 😈",
    "You're nothing but a walking tissue for my load, bitch 💦",
    "I'll break your back and your pride in the same night 🔥",
    "Tell your dad I said thanks for raising such easy whores 😂",
    "I'll choke you on my cock until your eyes water, slut 💀",
    "Your pussy is public property and I'm the main shareholder 😈",
    "I'll fuck you stupid then fuck your mom to celebrate 🤣",
    "Spread your legs or I'll spread them for you, whore 🔥",
    "I'll cum in every hole you have and still ask for more 💦",
    "Your body exists for one reason — to take my dick 😂",
    "I'll make your mom pregnant and force you to babysit 💀",
    "Kneel down and thank me for even looking at you, bitch 😈",
    "I'll destroy that tight ass until it remembers only me 🔥",
    "Your sister begged for it, your mom paid for it 🤣",
    "I'll use your throat like a fleshlight, you dumb slut 💦",
    "You're a cumstain with legs and I'm about to prove it 😂",
    "I'll fuck your attitude out of you one thrust at a time 💀",
    "Call me daddy while I ruin what's left of your dignity 😈",
    "I'll leave you dripping and still not satisfied, whore 🔥",
]

def load_json(file):
    if os.path.exists(file):
        try:
            with open(file, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_json(file, data):
    with open(file, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_userbot_commands(client, owner_id):
    START_TIME = datetime.now()
    authorized_users = {owner_id}

    auth_data = load_json(AUTHORIZED_FILE)
    authorized_users.update(auth_data.get(str(owner_id), []))

    def save_authorized():
        data = load_json(AUTHORIZED_FILE)
        data[str(owner_id)] = list(authorized_users)
        save_json(AUTHORIZED_FILE, data)

    spam_active = {}
    raid_active = {}
    sraid_active = {}
    braid_active = {}
    eraid_active = {}
    tagall_active = {}
    replyraid_targets = {}  # chat_id -> set of user_ids

    def save_chat(chat_id):
        data = load_json(CHATS_FILE)
        chats = set(data.get(str(owner_id), []))
        chats.add(chat_id)
        data[str(owner_id)] = list(chats)
        save_json(CHATS_FILE, data)

    @client.on(events.NewMessage(incoming=True))
    async def track_and_replyraid(event):
        if event.is_group or event.is_channel:
            save_chat(event.chat_id)

        # Replyraid logic
        targets = replyraid_targets.get(event.chat_id, set())
        if not targets or event.sender_id not in targets:
            return
        if event.sender_id == (await event.client.get_me()).id:
            return

        me = await event.client.get_me()
        is_reply_to_me = False
        is_mention = False

        if event.is_reply:
            try:
                r = await event.get_reply_message()
                if r and r.sender_id == me.id:
                    is_reply_to_me = True
            except:
                pass

        if event.message.mentioned or (event.raw_text and me.username and f"@{me.username}".lower() in event.raw_text.lower()):
            is_mention = True

        if is_reply_to_me or is_mention:
            mix = list(RAID_MESSAGES) + list(BRAID_MESSAGES)
            if not mix:
                return
            try:
                await event.reply(random.choice(mix), parse_mode="md")
            except:
                pass

    async def safe_delete(event):
        try:
            await event.delete()
        except:
            pass

    async def get_owner_mention():
        try:
            owner = await client.get_entity(owner_id)
            if owner.username:
                return f"[{owner.first_name or owner.username}](https://t.me/{owner.username})"
            return f"[{owner.first_name or 'Owner'}](tg://user?id={owner_id})"
        except:
            return f"[Owner](tg://user?id={owner_id})"

    async def send_welcome(event, edit=False):
        welcome_data = load_json(WELCOME_FILE)
        custom = welcome_data.get(str(owner_id))

        try:
            real_owner = await event.client.get_entity(owner_id)
            owner_url = f"https://t.me/{real_owner.username}" if real_owner.username else f"tg://user?id={owner_id}"
        except:
            owner_url = f"tg://user?id={owner_id}"

        buttons = [
            [Button.url("👑 𝐎ᴡɴᴇʀ 👑", owner_url)],
            [Button.inline("📜 𝐂ᴏᴍᴍᴀɴᴅs 📜", data="show_commands")]
        ]

        default_text = (
            "╔══════════════════════╗\n"
            "     ✨ 𝐖𝐄𝐋𝐂𝐎𝐌𝐄 ✨\n"
            "╚══════════════════════╝\n\n"
            "❝ This is a powerful Clone Bot ❞\n"
            "❝ Hosted by @userbot_hostbot ❞\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "🔹 Fast • Secure • Stylish\n"
            "🔹 Full control in your hands\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            "👉 Tap **Commands** to explore\n"
            "👉 Only authorized users can use features\n\n"
            "「 Stay powerful 」"
        )

        text = custom["text"] if custom and custom.get("text") else default_text
        media = custom.get("media") if custom else None

        try:
            if edit:
                if media and os.path.exists(media):
                    await event.delete()
                    await event.client.send_file(event.chat_id, media, caption=text, buttons=buttons, parse_mode="md")
                else:
                    await event.edit(text, buttons=buttons, parse_mode="md")
            else:
                if media and os.path.exists(media):
                    await event.reply(file=media, message=text, buttons=buttons, parse_mode="md")
                else:
                    await event.reply(text, buttons=buttons, parse_mode="md")
        except Exception as e:
            try:
                await event.reply(text, buttons=buttons, parse_mode="md")
            except:
                pass

    # ===================== START =====================
    @client.on(events.NewMessage(pattern=r"^/start$"))
    async def start_clone(event):
        await send_welcome(event)

    # ===================== MAIN MENU =====================
    @client.on(events.CallbackQuery(data=b"show_commands"))
    async def show_commands(event):
        if event.sender_id not in authorized_users:
            await event.answer("You are not authorized!", alert=True)
            return
        buttons = [
            [Button.inline("🏓 𝐏ɪɴɢ 🏓", data="cmd_ping"), Button.inline("🔐 𝐀ᴜᴛʜ 🔐", data="cmd_auth")],
            [Button.inline("❌ 𝐃ᴀᴜᴛʜ ❌", data="cmd_dauth"), Button.inline("👥 𝐀ᴜᴛʜᴜsᴇʀs 👥", data="cmd_authusers")],
            [Button.inline("💬 𝐒ᴘᴀᴍ 💬", data="cmd_spam"), Button.inline("💥 𝐑ᴀɪᴅ 💥", data="cmd_raid")],
            [Button.inline("💀 𝐁ʀᴀɪᴅ 💀", data="cmd_braid"), Button.inline("💌 𝐒ʀᴀɪᴅ 💌", data="cmd_sraid")],
            [Button.inline("🇬🇧 𝐄ʀᴀɪᴅ 🇬🇧", data="cmd_eraid"), Button.inline("🎯 𝐑ᴇᴘʟʏʀᴀɪᴅ 🎯", data="cmd_replyraid")],
            [Button.inline("📢 𝐓ᴀɢᴀʟʟ 📢", data="cmd_tagall"), Button.inline("📡 𝐁ʀᴏᴀᴅᴄᴀsᴛ 📡", data="cmd_broadcast")],
            [Button.inline("🚫 𝐁ᴀɴᴀʟʟ 🚫", data="cmd_banall"), Button.inline("👢 𝐊ɪᴄᴋᴀʟʟ 👢", data="cmd_kickall")],
            [Button.inline("🔇 𝐌ᴜᴛᴇᴀʟʟ 🔇", data="cmd_muteall"), Button.inline("🔊 𝐔ɴᴍᴜᴛᴇᴀʟʟ 🔊", data="cmd_unmuteall")],
            [Button.inline("🧹 𝐏ᴜʀɢᴇ 🧹", data="cmd_purge"), Button.inline("🗑️ 𝐃ᴇʟ 🗑️", data="cmd_del")],
            [Button.inline("🆔 𝐈ᴅ 🆔", data="cmd_id"), Button.inline("ℹ️ 𝐈ɴғᴏ ℹ️", data="cmd_info")],
            [Button.inline("⬆️ 𝐏ʀᴏᴍᴏᴛᴇ ⬆️", data="cmd_promote"), Button.inline("⬇️ 𝐃ᴇᴍᴏᴛᴇ ⬇️", data="cmd_demote")],
            [Button.inline("📌 𝐏ɪɴ 📌", data="cmd_pin"), Button.inline("📍 𝐔ɴᴘɪɴ 📍", data="cmd_unpin")],
            [Button.inline("🚪 𝐋ᴇᴀᴠᴇ 🚪", data="cmd_leave"), Button.inline("⚠️ 𝐖ᴀʀɴ ⚠️", data="cmd_warn")],
            [Button.inline("🌐 𝐆ʙᴀɴ 🌐", data="cmd_gban"), Button.inline("🔓 𝐔ɴɢʙᴀɴ 🔓", data="cmd_ungban")],
            [Button.inline("🔥 𝐅ᴜɴ 🔥", data="show_fun"), Button.inline("⏹ 𝐒ᴛᴏᴘ ⏹", data="cmd_stops")],
            [Button.inline("👋 𝐒ᴇᴛᴡᴇʟᴄᴏᴍᴇ 👋", data="cmd_setwelcome"), Button.inline("🔄 𝐑ᴇsᴇᴛᴡᴇʟᴄᴏᴍᴇ 🔄", data="cmd_resetwelcome")],
            [Button.inline("⬅️ 𝐁ᴀᴄᴋ ⬅️", data="back_to_start")]
        ]
        await event.edit(
            "╔══════════════════════╗\n"
            "   ✨ 𝐂𝐎𝐌𝐌𝐀𝐍𝐃 𝐌𝐄𝐍𝐔 ✨\n"
            "╚══════════════════════╝\n\n"
            "Select a command for details 👇",
            buttons=buttons
        )

    @client.on(events.CallbackQuery(data=b"show_fun"))
    async def show_fun(event):
        if event.sender_id not in authorized_users:
            await event.answer("You are not authorized!", alert=True)
            return
        buttons = [
            [Button.inline("🍌 𝐅ᴜᴄᴋ 🍌", data="cmd_fuck"), Button.inline("💦 𝐒ᴇx 💦", data="cmd_sex")],
            [Button.inline("👄 𝐁ᴊ 👄", data="cmd_bj"), Button.inline("🥵 𝐌ᴏᴀɴ 🥵", data="cmd_moan")],
            [Button.inline("🔥 𝐒ᴛʀɪᴘ 🔥", data="cmd_strip"), Button.inline("😈 𝐇ᴏʀɴʏ 😈", data="cmd_horny")],
            [Button.inline("🍑 𝐑ɪᴅᴇ 🍑", data="cmd_ride"), Button.inline("💢 𝐒ᴘᴀɴᴋ 💢", data="cmd_spank")],
            [Button.inline("⬅️ 𝐁ᴀᴄᴋ ⬅️", data="show_commands")]
        ]
        await event.edit(
            "╔══════════════════════╗\n"
            "   🔥 𝐅𝐔𝐍 𝐒𝐄𝐂𝐓𝐈𝐎𝐍 🔥\n"
            "╚══════════════════════╝\n\n"
            "Adult / dark commands 👇",
            buttons=buttons
        )

    @client.on(events.CallbackQuery(data=b"back_to_start"))
    async def back_to_start(event):
        await send_welcome(event, edit=True)

    @client.on(events.CallbackQuery(pattern=b"cmd_"))
    async def command_detail(event):
        if event.sender_id not in authorized_users:
            await event.answer("You are not authorized!", alert=True)
            return
        data = event.data.decode("utf-8")
        details = {
            "cmd_ping": "🏓 **Ping**\n\n`/ping`\n\nHacker-style ping with speed, uptime and clickable Owner.",
            "cmd_auth": "🔐 **Auth**\n\n`/auth @user` or reply\n\nGrant bot access (Owner only).",
            "cmd_dauth": "❌ **Dauth**\n\n`/dauth @user` or reply\n\nRemove access (Owner only).",
            "cmd_authusers": "👥 **Authusers**\n\n`/authusers`\n\nList authorized users (Owner only).",
            "cmd_spam": "💬 **Spam**\n\n`/spam 10 hello`\nReply + `/spam 10` to spam media/text\n`/stopspam`",
            "cmd_raid": "💥 **Raid**\n\n`/raid 20`\n`/raid 20 @user`\n`/stopraid`",
            "cmd_braid": "💀 **Braid**\n\n`/braid 10`\n`/braid 10 @user`\n`/stopbraid`",
            "cmd_sraid": "💌 **Sraid**\n\n`/sraid 15`\n`/sraid 15 @user`\n`/stopsraid`",
            "cmd_eraid": "🇬🇧 **Eraid**\n\n`/eraid 20`\n`/eraid 20 @user`\n\nEnglish abuse raid.\n`/stoperaid`",
            "cmd_replyraid": "🎯 **Replyraid**\n\n`/replyraid` (reply to user)\n`/replyraid @user`\n\nAuto-abuse when target replies/mentions you.\n`/stopreplyraid`",
            "cmd_tagall": "📢 **Tagall**\n\n`/tagall your message`\n`/stoptagall`",
            "cmd_broadcast": "📡 **Broadcast**\n\n`/broadcast message`",
            "cmd_banall": "🚫 **Banall**\n\n`/banall`\n`/banall -100xxxxxxxxxx`",
            "cmd_kickall": "👢 **Kickall**\n\n`/kickall`\n\nKick all members.",
            "cmd_muteall": "🔇 **Muteall**\n\n`/muteall`",
            "cmd_unmuteall": "🔊 **Unmuteall**\n\n`/unmuteall`",
            "cmd_purge": "🧹 **Purge**\n\nReply to a message + `/purge`\n\nDeletes from that message to now.",
            "cmd_del": "🗑️ **Del**\n\nReply + `/del`\n\nDelete that message.",
            "cmd_id": "🆔 **Id**\n\n`/id` or reply\n\nShow user/chat ID.",
            "cmd_info": "ℹ️ **Info**\n\n`/info` or reply or `/info @user`",
            "cmd_promote": "⬆️ **Promote**\n\n`/promote @user` or reply",
            "cmd_demote": "⬇️ **Demote**\n\n`/demote @user` or reply",
            "cmd_pin": "📌 **Pin**\n\nReply + `/pin`",
            "cmd_unpin": "📍 **Unpin**\n\n`/unpin`",
            "cmd_leave": "🚪 **Leave**\n\n`/leave`\n\nBot leaves the group.",
            "cmd_warn": "⚠️ **Warn**\n\nReply + `/warn`\n`/warns` (reply) to check",
            "cmd_gban": "🌐 **Gban**\n\nReply + `/gban`",
            "cmd_ungban": "🔓 **Ungban**\n\nReply + `/ungban`",
            "cmd_stops": "⏹ **Stop**\n\n`/stopspam` `/stopraid` `/stopbraid`\n`/stopsraid` `/stoperaid` `/stoptagall`\n`/stopreplyraid`",
            "cmd_setwelcome": "👋 **Setwelcome**\n\nReply to text/photo + `/setwelcome`\n\nPhoto + caption both saved.",
            "cmd_resetwelcome": "🔄 **Resetwelcome**\n\n`/resetwelcome`",
            "cmd_fuck": "🍌 **Fuck**\n\n`/fuck`\n\nText animation scene.",
            "cmd_sex": "💦 **Sex**\n\n`/sex`",
            "cmd_bj": "👄 **Bj**\n\n`/bj`",
            "cmd_moan": "🥵 **Moan**\n\n`/moan`",
            "cmd_strip": "🔥 **Strip**\n\n`/strip`",
            "cmd_horny": "😈 **Horny**\n\n`/horny`",
            "cmd_ride": "🍑 **Ride**\n\n`/ride`",
            "cmd_spank": "💢 **Spank**\n\n`/spank`",
        }
        text = details.get(data, "Command not found.")
        back = "show_fun" if data in ("cmd_fuck", "cmd_sex", "cmd_bj", "cmd_moan", "cmd_strip", "cmd_horny", "cmd_ride", "cmd_spank") else "show_commands"
        await event.edit(text, buttons=[[Button.inline("⬅️ 𝐁ᴀᴄᴋ ⬅️", data=back)]], parse_mode="md")

    # ===================== PING =====================
    @client.on(events.NewMessage(pattern=r"^/ping$"))
    async def ping_clone(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        msg = await event.reply("`>` **booting kernel...**")
        await asyncio.sleep(0.3)
        await msg.edit("`>` **booting kernel...**\n`[██▒▒▒▒▒▒▒▒] 20%`")
        await asyncio.sleep(0.25)
        await msg.edit("`>` **injecting payload...**\n`[█████▒▒▒▒▒] 50%`")
        await asyncio.sleep(0.25)
        await msg.edit("`>` **bypassing firewall...**\n`[████████▒▒] 80%`")
        await asyncio.sleep(0.25)
        await msg.edit("`>` **ACCESS GRANTED**\n`[██████████] 100%`")
        await asyncio.sleep(0.35)

        start = time.time()
        speed = round((time.time() - start + 0.05) * 1000, 2)
        uptime = datetime.now() - START_TIME
        d, r = uptime.days, uptime.seconds
        h, r = divmod(r, 3600)
        m, s = divmod(r, 60)
        owner_m = await get_owner_mention()

        await msg.edit(
            f"**❏  ❖ 𝐙𝐔𝐃𝐎 ™ ╮**\n"
            f"**├• ❖ Speed — `{speed} ms`**\n"
            f"**├• ❖ Uptime — `{d}d {h}h {m}m {s}s`**\n"
            f"**├• ❖ Status — `ONLINE 🟢`**\n"
            f"**└• ❖ Owner — {owner_m}**",
            parse_mode="md"
        )

    # ===================== AUTH =====================
    @client.on(events.NewMessage(pattern=r"^/auth(?:\s+(.+))?$"))
    async def auth_user(event):
        if event.sender_id != owner_id:
            await event.reply("**Only owner can use this!**")
            return
        target = event.pattern_match.group(1)
        try:
            if event.is_reply:
                user_id = (await (await event.get_reply_message()).get_sender()).id
            elif target:
                t = target.strip()
                user = await event.client.get_entity(t if t.startswith("@") else int(t))
                user_id = user.id
            else:
                await event.reply("**Reply to a user or use** `/auth @user`")
                return
        except:
            await event.reply("**Invalid username or ID.**")
            return
        if user_id in authorized_users:
            await event.reply("**Already authorized.**")
            return
        authorized_users.add(user_id)
        save_authorized()
        await event.reply(f"**User `{user_id}` authorized.**")

    @client.on(events.NewMessage(pattern=r"^/dauth(?:\s+(.+))?$"))
    async def dauth_user(event):
        if event.sender_id != owner_id:
            await event.reply("**Only owner can use this!**")
            return
        target = event.pattern_match.group(1)
        try:
            if event.is_reply:
                user_id = (await (await event.get_reply_message()).get_sender()).id
            elif target:
                t = target.strip()
                user = await event.client.get_entity(t if t.startswith("@") else int(t))
                user_id = user.id
            else:
                await event.reply("**Reply or use** `/dauth @user`")
                return
        except:
            await event.reply("**Invalid username or ID.**")
            return
        if user_id == owner_id:
            await event.reply("**Cannot remove owner.**")
            return
        authorized_users.discard(user_id)
        save_authorized()
        await event.reply(f"**Access removed for `{user_id}`.**")

    @client.on(events.NewMessage(pattern=r"^/authusers$"))
    async def auth_users_list(event):
        if event.sender_id != owner_id:
            await event.reply("**Only owner can use this!**")
            return
        text = "**Authorized Users:**\n\n"
        for uid in authorized_users:
            text += f"• `{uid}` {'(Owner)' if uid == owner_id else ''}\n"
        await event.reply(text)

    # ===================== WELCOME =====================
    @client.on(events.NewMessage(pattern=r"^/setwelcome$"))
    async def set_welcome(event):
        if event.sender_id != owner_id:
            await event.reply("**Only owner can use this!**")
            return
        replied = await event.get_reply_message()
        if not replied:
            await event.reply("**Reply to a text/photo message with** `/setwelcome`")
            return
        data = load_json(WELCOME_FILE)
        entry = {"text": replied.text or replied.message or "Welcome!", "media": None}
        if replied.media:
            try:
                path = await event.client.download_media(
                    replied, file=os.path.join(WELCOME_MEDIA_DIR, f"{owner_id}")
                )
                entry["media"] = path
            except:
                pass
        data[str(owner_id)] = entry
        save_json(WELCOME_FILE, data)
        await event.reply("**Welcome saved** (text" + (" + photo" if entry["media"] else "") + ").")

    @client.on(events.NewMessage(pattern=r"^/resetwelcome$"))
    async def reset_welcome(event):
        if event.sender_id != owner_id:
            await event.reply("**Only owner can use this!**")
            return
        data = load_json(WELCOME_FILE)
        if str(owner_id) in data:
            med = data[str(owner_id)].get("media")
            if med and os.path.exists(med):
                try:
                    os.remove(med)
                except:
                    pass
            del data[str(owner_id)]
            save_json(WELCOME_FILE, data)
        await event.reply("**Welcome reset to default.**")

    # ===================== SPAM =====================
    @client.on(events.NewMessage(pattern=r"^/spam\s+(\d+)(?:\s+([\s\S]+))?$"))
    async def spam_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        try:
            count = int(event.pattern_match.group(1))
            custom_text = event.pattern_match.group(2)
            if count <= 0 or count > 150:
                await event.reply("**Count 1-150 only.**")
                return
            key = (event.sender_id, event.chat_id)
            spam_active[key] = True
            replied = await event.get_reply_message()
            await safe_delete(event)
            for _ in range(count):
                if not spam_active.get(key):
                    break
                try:
                    if replied and custom_text:
                        await event.client.send_message(event.chat_id, custom_text.strip(), reply_to=replied.id)
                    elif replied and not custom_text:
                        if replied.media:
                            await event.client.send_file(event.chat_id, replied.media, caption=replied.text or None)
                        else:
                            await event.client.send_message(event.chat_id, replied.text or "")
                    elif custom_text:
                        await event.client.send_message(event.chat_id, custom_text.strip())
                    await asyncio.sleep(0.15)
                except:
                    continue
            spam_active.pop(key, None)
        except Exception as e:
            try:
                await event.client.send_message(event.chat_id, f"**Spam Error:** `{e}`")
            except:
                pass

    @client.on(events.NewMessage(pattern=r"^/stopspam$"))
    async def stop_spam(event):
        if event.sender_id not in authorized_users:
            return
        key = (event.sender_id, event.chat_id)
        spam_active[key] = False
        await event.reply("**Spam stopped.**" if key in spam_active else "**No active spam.**")

    # ===================== GENERIC RAID HELPER =====================
    async def run_raid(event, count, target, active_dict, msg_list, delay=0.15, max_count=200):
        if count <= 0 or count > max_count:
            await event.reply(f"**Count 1-{max_count} only.**")
            return
        if not msg_list:
            await event.reply("**Message list is empty.**")
            return
        mention = ""
        if target:
            try:
                t = target.strip()
                user = await event.client.get_entity(t if t.startswith("@") else int(t))
                mention = f"@{user.username}" if user.username else f"[{user.first_name}](tg://user?id={user.id})"
            except:
                await event.reply("**Invalid username or ID.**")
                return
        key = (event.sender_id, event.chat_id)
        active_dict[key] = True
        replied = await event.get_reply_message()
        await safe_delete(event)
        for _ in range(count):
            if not active_dict.get(key):
                break
            try:
                msg = random.choice(msg_list)
                final = f"{mention} {msg}" if mention else msg
                if replied:
                    await event.client.send_message(event.chat_id, final, reply_to=replied.id, parse_mode="md")
                else:
                    await event.client.send_message(event.chat_id, final, parse_mode="md")
                await asyncio.sleep(delay)
            except:
                continue
        active_dict.pop(key, None)

    @client.on(events.NewMessage(pattern=r"^/raid\s+(\d+)(?:\s+(@?\w+|\d+))?$"))
    async def raid_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        await run_raid(event, int(event.pattern_match.group(1)), event.pattern_match.group(2), raid_active, RAID_MESSAGES)

    @client.on(events.NewMessage(pattern=r"^/stopraid$"))
    async def stop_raid(event):
        if event.sender_id not in authorized_users:
            return
        raid_active[(event.sender_id, event.chat_id)] = False
        await event.reply("**Raid stopped.**")

    @client.on(events.NewMessage(pattern=r"^/braid\s+(\d+)(?:\s+(@?\w+|\d+))?$"))
    async def braid_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        await run_raid(event, int(event.pattern_match.group(1)), event.pattern_match.group(2), braid_active, BRAID_MESSAGES, 0.35, 50)

    @client.on(events.NewMessage(pattern=r"^/stopbraid$"))
    async def stop_braid(event):
        if event.sender_id not in authorized_users:
            return
        braid_active[(event.sender_id, event.chat_id)] = False
        await event.reply("**Braid stopped.**")

    @client.on(events.NewMessage(pattern=r"^/sraid\s+(\d+)(?:\s+(@?\w+|\d+))?$"))
    async def sraid_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        await run_raid(event, int(event.pattern_match.group(1)), event.pattern_match.group(2), sraid_active, SHAYARI_MESSAGES, 0.2, 100)

    @client.on(events.NewMessage(pattern=r"^/stopsraid$"))
    async def stop_sraid(event):
        if event.sender_id not in authorized_users:
            return
        sraid_active[(event.sender_id, event.chat_id)] = False
        await event.reply("**Sraid stopped.**")

    @client.on(events.NewMessage(pattern=r"^/eraid\s+(\d+)(?:\s+(@?\w+|\d+))?$"))
    async def eraid_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        await run_raid(event, int(event.pattern_match.group(1)), event.pattern_match.group(2), eraid_active, ERAID_MESSAGES, 0.15, 200)

    @client.on(events.NewMessage(pattern=r"^/stoperaid$"))
    async def stop_eraid(event):
        if event.sender_id not in authorized_users:
            return
        eraid_active[(event.sender_id, event.chat_id)] = False
        await event.reply("**Eraid stopped.**")

    # ===================== REPLYRAID =====================
    @client.on(events.NewMessage(pattern=r"^/replyraid(?:\s+(.+))?$"))
    async def replyraid_cmd(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        target = event.pattern_match.group(1)
        try:
            if event.is_reply:
                uid = (await (await event.get_reply_message()).get_sender()).id
            elif target:
                t = target.strip()
                user = await event.client.get_entity(t if t.startswith("@") else int(t))
                uid = user.id
            else:
                await event.reply("**Reply to user or** `/replyraid @user`")
                return
        except:
            await event.reply("**Invalid user.**")
            return
        replyraid_targets.setdefault(event.chat_id, set()).add(uid)
        await event.reply(f"**Replyraid ON for** `{uid}`\nUse `/stopreplyraid` to stop.")

    @client.on(events.NewMessage(pattern=r"^/stopreplyraid$"))
    async def stop_replyraid(event):
        if event.sender_id not in authorized_users:
            return
        if event.chat_id in replyraid_targets:
            replyraid_targets[event.chat_id].clear()
        await event.reply("**Replyraid stopped.**")

    # ===================== TAGALL =====================
    @client.on(events.NewMessage(pattern=r"^/tagall(?:\s+([\s\S]+))?$"))
    async def tagall_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        if not event.is_group:
            await event.reply("**Groups only.**")
            return
        custom_msg = event.pattern_match.group(1)
        if not custom_msg:
            await event.reply("**Usage:** `/tagall message`")
            return
        key = (event.sender_id, event.chat_id)
        tagall_active[key] = True
        await safe_delete(event)
        status = await event.client.send_message(event.chat_id, "**Tagall started...** `/stoptagall` to stop")
        count = 0
        try:
            async for user in event.client.iter_participants(event.chat_id):
                if not tagall_active.get(key):
                    break
                if user.bot or user.deleted or user.is_self:
                    continue
                mention = f"@{user.username}" if user.username else f"[{user.first_name or 'User'}](tg://user?id={user.id})"
                await event.client.send_message(event.chat_id, f"{mention} {custom_msg.strip()}", parse_mode="md")
                count += 1
                await asyncio.sleep(1.5)
        except Exception as e:
            await status.edit(f"**Error:** `{e}`")
            tagall_active.pop(key, None)
            return
        tagall_active.pop(key, None)
        await status.edit(f"**Tagall complete** — `{count}` tagged")

    @client.on(events.NewMessage(pattern=r"^/stoptagall$"))
    async def stop_tagall(event):
        if event.sender_id not in authorized_users:
            return
        tagall_active[(event.sender_id, event.chat_id)] = False
        await event.reply("**Tagall stopped.**")

    # ===================== BROADCAST =====================
    @client.on(events.NewMessage(pattern=r"^/broadcast\s+([\s\S]+)"))
    async def broadcast_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        message = event.pattern_match.group(1).strip()
        chats = load_json(CHATS_FILE).get(str(owner_id), [])
        if not chats:
            await event.reply("**No groups saved yet.**")
            return
        status = await event.reply("**Broadcasting...**")
        sent = failed = 0
        for cid in chats:
            try:
                await event.client.send_message(int(cid), message)
                sent += 1
                await asyncio.sleep(0.7)
            except:
                failed += 1
        await status.edit(f"**Done** — Sent: `{sent}` | Failed: `{failed}`")

    # ===================== BANALL =====================
    @client.on(events.NewMessage(pattern=r"^/banall(?:\s+(-?\d+))?$"))
    async def banall_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        chat_id = event.pattern_match.group(1)
        target_chat = int(chat_id) if chat_id else event.chat_id
        if not chat_id and not event.is_group:
            await event.reply("**Usage:** `/banall` or `/banall -100xxxxxxxxxx`")
            return
        await event.reply("**Banning all...**")
        banned = 0
        try:
            async for user in event.client.iter_participants(target_chat):
                if user.bot or user.is_self:
                    continue
                try:
                    await event.client(EditBannedRequest(target_chat, user.id, ChatBannedRights(until_date=None, view_messages=True)))
                    banned += 1
                    await asyncio.sleep(0.05)
                except:
                    continue
        except Exception as e:
            await event.reply(f"**Error:** `{e}`")
            return
        await event.reply(f"**Banall complete** — `{banned}` banned")

# ===================== KICK / MUTE =====================
    @client.on(events.NewMessage(pattern=r"^/kickall$"))
    async def kickall_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        if not event.is_group:
            await event.reply("**Groups only.**")
            return
        await event.reply("**Kicking all...**")
        n = 0
        async for user in event.client.iter_participants(event.chat_id):
            if user.bot or user.is_self:
                continue
            try:
                await event.client.kick_participant(event.chat_id, user.id)
                n += 1
                await asyncio.sleep(0.08)
            except:
                continue
        await event.reply(f"**Kickall complete** — `{n}` kicked")

    @client.on(events.NewMessage(pattern=r"^/muteall$"))
    async def muteall_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        if not event.is_group:
            await event.reply("**Groups only.**")
            return
        await event.reply("**Muting all...**")
        rights = ChatBannedRights(until_date=None, send_messages=True)
        n = 0
        async for user in event.client.iter_participants(event.chat_id):
            if user.bot or user.is_self:
                continue
            try:
                await event.client(EditBannedRequest(event.chat_id, user.id, rights))
                n += 1
                await asyncio.sleep(0.08)
            except:
                continue
        await event.reply(f"**Muteall complete** — `{n}` muted")

    @client.on(events.NewMessage(pattern=r"^/unmuteall$"))
    async def unmuteall_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        if not event.is_group:
            await event.reply("**Groups only.**")
            return
        await event.reply("**Unmuting all...**")
        rights = ChatBannedRights(until_date=None, send_messages=False)
        n = 0
        async for user in event.client.iter_participants(event.chat_id):
            if user.bot or user.is_self:
                continue
            try:
                await event.client(EditBannedRequest(event.chat_id, user.id, rights))
                n += 1
                await asyncio.sleep(0.08)
            except:
                continue
        await event.reply(f"**Unmuteall complete** — `{n}` unmuted")

    # ===================== PURGE (no GetHistoryRequest) =====================
    @client.on(events.NewMessage(pattern=r"^/purge$"))
    async def purge_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        replied = await event.get_reply_message()
        if not replied:
            await event.reply("**Reply to a message then use** `/purge`")
            return
        try:
            start_id = replied.id
            end_id = event.id
            ids = list(range(start_id, end_id + 1))
            for i in range(0, len(ids), 100):
                chunk = ids[i:i + 100]
                try:
                    await event.client.delete_messages(event.chat_id, chunk)
                except:
                    pass
                await asyncio.sleep(0.2)
            await event.client.send_message(event.chat_id, "**Purge complete.**")
        except Exception as e:
            await event.reply(f"**Error:** `{e}`")

    @client.on(events.NewMessage(pattern=r"^/del$"))
    async def del_command(event):
        if event.sender_id not in authorized_users:
            return
        replied = await event.get_reply_message()
        if not replied:
            await event.reply("**Reply to a message +** `/del`")
            return
        try:
            await replied.delete()
            await safe_delete(event)
        except Exception as e:
            await event.reply(f"**Error:** `{e}`")

    # ===================== ID / INFO =====================
    @client.on(events.NewMessage(pattern=r"^/id$"))
    async def id_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        if event.is_reply:
            user = await (await event.get_reply_message()).get_sender()
            await event.reply(f"**User ID:** `{user.id}`\n**Chat ID:** `{event.chat_id}`")
        else:
            await event.reply(f"**Your ID:** `{event.sender_id}`\n**Chat ID:** `{event.chat_id}`")

    @client.on(events.NewMessage(pattern=r"^/info(?:\s+(.+))?$"))
    async def info_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        target = event.pattern_match.group(1)
        try:
            if event.is_reply:
                user = await (await event.get_reply_message()).get_sender()
            elif target:
                t = target.strip()
                user = await event.client.get_entity(t if t.startswith("@") else int(t))
            else:
                user = await event.get_sender()
            await event.reply(
                f"**Name:** {user.first_name or ''} {user.last_name or ''}\n"
                f"**Username:** @{user.username if user.username else 'None'}\n"
                f"**ID:** `{user.id}`\n"
                f"**Bot:** `{user.bot}`"
            )
        except Exception as e:
            await event.reply(f"**Error:** `{e}`")

    # ===================== PROMOTE / DEMOTE =====================
    @client.on(events.NewMessage(pattern=r"^/promote(?:\s+(.+))?$"))
    async def promote_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        if not event.is_group:
            await event.reply("**Groups only.**")
            return
        target = event.pattern_match.group(1)
        try:
            if event.is_reply:
                user = await (await event.get_reply_message()).get_sender()
            elif target:
                t = target.strip()
                user = await event.client.get_entity(t if t.startswith("@") else int(t))
            else:
                await event.reply("**Reply or** `/promote @user`")
                return
            rights = ChatAdminRights(
                change_info=True, delete_messages=True, ban_users=True,
                invite_users=True, pin_messages=True, manage_call=True
            )
            await event.client(EditAdminRequest(event.chat_id, user.id, rights, rank="Admin"))
            await event.reply(f"**Promoted** `{user.id}`")
        except Exception as e:
            await event.reply(f"**Error:** `{e}`")

    @client.on(events.NewMessage(pattern=r"^/demote(?:\s+(.+))?$"))
    async def demote_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        if not event.is_group:
            await event.reply("**Groups only.**")
            return
        target = event.pattern_match.group(1)
        try:
            if event.is_reply:
                user = await (await event.get_reply_message()).get_sender()
            elif target:
                t = target.strip()
                user = await event.client.get_entity(t if t.startswith("@") else int(t))
            else:
                await event.reply("**Reply or** `/demote @user`")
                return
            rights = ChatAdminRights(
                change_info=False, delete_messages=False, ban_users=False,
                invite_users=False, pin_messages=False, manage_call=False
            )
            await event.client(EditAdminRequest(event.chat_id, user.id, rights, rank=""))
            await event.reply(f"**Demoted** `{user.id}`")
        except Exception as e:
            await event.reply(f"**Error:** `{e}`")

    # ===================== PIN =====================
    @client.on(events.NewMessage(pattern=r"^/pin$"))
    async def pin_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        replied = await event.get_reply_message()
        if not replied:
            await event.reply("**Reply +** `/pin`")
            return
        try:
            await event.client.pin_message(event.chat_id, replied.id)
            await event.reply("**Pinned.**")
        except Exception as e:
            await event.reply(f"**Error:** `{e}`")

#

    @client.on(events.NewMessage(pattern=r"^/unpin$"))
    async def unpin_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        try:
            await event.client.unpin_message(event.chat_id)
            await event.reply("**Unpinned.**")
        except Exception as e:
            await event.reply(f"**Error:** `{e}`")

    @client.on(events.NewMessage(pattern=r"^/leave$"))
    async def leave_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        if not event.is_group:
            await event.reply("**Groups only.**")
            return
        await event.reply("**Leaving...**")
        await asyncio.sleep(1)
        await event.client.delete_dialog(event.chat_id)

    # ===================== WARN / GBAN =====================
    @client.on(events.NewMessage(pattern=r"^/warn$"))
    async def warn_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        replied = await event.get_reply_message()
        if not replied:
            await event.reply("**Reply +** `/warn`")
            return
        user = await replied.get_sender()
        data = load_json(WARNS_FILE)
        key = f"{event.chat_id}_{user.id}"
        data[key] = data.get(key, 0) + 1
        save_json(WARNS_FILE, data)
        await event.reply(f"**Warned** `{user.id}` — total: `{data[key]}`")

    @client.on(events.NewMessage(pattern=r"^/warns$"))
    async def warns_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        replied = await event.get_reply_message()
        if not replied:
            await event.reply("**Reply +** `/warns`")
            return
        user = await replied.get_sender()
        count = load_json(WARNS_FILE).get(f"{event.chat_id}_{user.id}", 0)
        await event.reply(f"**Warns for `{user.id}`:** `{count}`")

    @client.on(events.NewMessage(pattern=r"^/gban$"))
    async def gban_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        replied = await event.get_reply_message()
        if not replied:
            await event.reply("**Reply +** `/gban`")
            return
        user = await replied.get_sender()
        gban_data = load_json(GBAN_FILE)
        gl = set(gban_data.get(str(owner_id), []))
        gl.add(user.id)
        gban_data[str(owner_id)] = list(gl)
        save_json(GBAN_FILE, gban_data)
        chats = load_json(CHATS_FILE).get(str(owner_id), [])
        n = 0
        for cid in chats:
            try:
                await event.client(EditBannedRequest(int(cid), user.id, ChatBannedRights(until_date=None, view_messages=True)))
                n += 1
                await asyncio.sleep(0.3)
            except:
                continue
        await event.reply(f"**Gbanned** `{user.id}` — chats: `{n}`")

    @client.on(events.NewMessage(pattern=r"^/ungban$"))
    async def ungban_command(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        replied = await event.get_reply_message()
        if not replied:
            await event.reply("**Reply +** `/ungban`")
            return
        user = await replied.get_sender()
        gban_data = load_json(GBAN_FILE)
        gl = set(gban_data.get(str(owner_id), []))
        gl.discard(user.id)
        gban_data[str(owner_id)] = list(gl)
        save_json(GBAN_FILE, gban_data)
        chats = load_json(CHATS_FILE).get(str(owner_id), [])
        n = 0
        rights = ChatBannedRights(until_date=None, view_messages=False)
        for cid in chats:
            try:
                await event.client(EditBannedRequest(int(cid), user.id, rights))
                n += 1
                await asyncio.sleep(0.3)
            except:
                continue
        await event.reply(f"**Ungbanned** `{user.id}` — chats: `{n}`")

    # ===================== FUN SECTION =====================
    FUCK_FRAMES = [
        ".\n.  o\n. /|\\     .___.\n. / \\     |   |\n.         |___|\n.           banana approaching...",
        ".\n.  o\n. /|\\    .___.\n. / \\    |   |\n.        |___|\n.     ~~~~ moving in...",
        ".\n.  o\n. /|\\   .___.\n. / \\   |   |\n.       |___|\n.    ~~~~ deeper...",
        ".\n.  o\n. /|\\  .___.\n. / \\  |   |\n.      |___|\n.   ~~~~ in...",
        ".\n.  o\n. /|\\ .___.\n. / \\ |   |\n.     |___|\n.  ~~~~ full...\n. ahh...",
        ".\n.  o\n. /|\\  .___.\n. / \\  |   |\n.      |___|\n.   ~~~~ out...",
        ".\n.  o\n. /|\\   .___.\n. / \\   |   |\n.       |___|\n.    ~~~~ in again...\n. umm...",
        ".\n.  o\n. /|\\  .___.\n. / \\  |   |\n.      |___|\n.   ~~~~ faster...",
        ".\n.  o\n. /|\\ .___.\n. / \\ |   |\n.     |___|\n.  ~~~~ ~~~~\n. hard...",
        ".\n.  o/\n. /|  .___.\n. / \\ |   |\n.     |___|\n.  ~~~~ done\n.\n. **Mission Complete**",
    ]

    @client.on(events.NewMessage(pattern=r"^/fuck$"))
    async def fuck_cmd(event):
        if event.sender_id not in authorized_users:
            await event.reply("**You are not authorized!**")
            return
        msg = await event.reply(f"**`{FUCK_FRAMES[0]}`**")
        for frame in FUCK_FRAMES[1:]:
            await asyncio.sleep(0.45)
            try:
                await msg.edit(f"**`{frame}`**")
            except:
                break

    @client.on(events.NewMessage(pattern=r"^/sex$"))
    async def sex_cmd(event):
        if event.sender_id not in authorized_users:
            return
        frames = [
            "`o/`  bed  `_o_`\n   getting closer...",
            "`o/` bed `_o_`\n  positions set...",
            "`o/`_o_\n  locked in...",
            "`o\~_o_`\n  rhythm on...",
            "`o~~_o_`\n  harder...",
            "`o~~~_o_`\n  almost...",
            "`o~~~~_o_`\n  **finished** 💦",
        ]
        msg = await event.reply(frames[0])
        for f in frames[1:]:
            await asyncio.sleep(0.5)
            try:
                await msg.edit(f)
            except:
                break

    @client.on(events.NewMessage(pattern=r"^/bj$"))
    async def bj_cmd(event):
        if event.sender_id not in authorized_users:
            return
        frames = [
            "`o`\n |\n ~~~  approaching...",
            "`o`\n |\n  ~~  closer...",
            "`o`\n |\n  \~   in mouth...",
            "`o`\n |\n \~    deeper...",
            "`o`\n\~|\~   full...\n gluck...",
            "`o`\n |\n \~    out...",
            "`o`\n\~|\~   again...\n **swallow** 💦",
        ]
        msg = await event.reply(frames[0])
        for f in frames[1:]:
            await asyncio.sleep(0.45)
            try:
                await msg.edit(f)
            except:
                break

    @client.on(events.NewMessage(pattern=r"^/moan$"))
    async def moan_cmd(event):
        if event.sender_id not in authorized_users:
            return
        moans = ["ahh\~", "umm..", "ngh!", "ahh ahh\~", "fuck\~", "deeper..", "yes\~", "ahh 💦"]
        msg = await event.reply("**...**")
        for _ in range(8):
            await asyncio.sleep(0.4)
            try:
                await msg.edit(f"**{random.choice(moans)}**")
            except:
                break
        await msg.edit("**...done**")

    @client.on(events.NewMessage(pattern=r"^/strip$"))
    async def strip_cmd(event):
        if event.sender_id not in authorized_users:
            return
        frames = [
            "`[FULL CLOTHES]`",
            "`[removing shirt...]`",
            "`[shirt off]`",
            "`[removing pants...]`",
            "`[pants off]`",
            "`[almost naked...]`",
            "`[NUDE]` 🔥",
        ]
        msg = await event.reply(frames[0])
        for f in frames[1:]:
            await asyncio.sleep(0.5)
            try:
                await msg.edit(f"**{f}**")
            except:
                break

    @client.on(events.NewMessage(pattern=r"^/horny$"))
    async def horny_cmd(event):
        if event.sender_id not in authorized_users:
            return
        lines = [
            "I'm so fucking horny right now 😈",
            "Need it deep and rough...",
            "Can't think straight, only one thing on my mind 🔥",
            "Come here. Now.",
            "I won't be gentle 💦",
        ]
        await event.reply(f"**{random.choice(lines)}**")

    @client.on(events.NewMessage(pattern=r"^/ride$"))
    async def ride_cmd(event):
        if event.sender_id not in authorized_users:
            return
        frames = [
            "`  o`\n` /|\\ ` on top...\n` / \\ `",
            "`  o`\n` /|\\ ` bouncing...\n` / \\ `",
            "`  o`\n` \~|\~ ` faster...\n` / \\ `",
            "`  o`\n` ~~ ` hard...\n` / \\ `",
            "`  o`\n` ~~~ ` **cumming** 💦",
        ]
        msg = await event.reply(frames[0])
        for f in frames[1:]:
            await asyncio.sleep(0.5)
            try:
                await msg.edit(f)
            except:
                break

    @client.on(events.NewMessage(pattern=r"^/spank$"))
    async def spank_cmd(event):
        if event.sender_id not in authorized_users:
            return
        frames = [
            "`hand raised...`",
            "`SLAP` 💢",
            "`again...`",
            "`SLAP SLAP` 💢💢",
            "`red marks...`",
            "`**spanked hard**` 🔥",
        ]
        msg = await event.reply(frames[0])
        for f in frames[1:]:
            await asyncio.sleep(0.4)
            try:
                await msg.edit(f"**{f}**")
            except:
                break
