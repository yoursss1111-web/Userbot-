# ---------------------------
# 𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ !! 𝐕16 Ultra 
# ---------------------------
import sys

def check_branding():
    try:
        with open(__file__, 'r', encoding='utf-8') as f:
            content = f.read()
            
            if "# 𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ !! 𝐕16 Ultra" not in content:
                print("Error: Unauthorized Modification Detected!")
                print("Original branding missing. Closing script...")
                sys.exit()
    except Exception:
        sys.exit()

check_branding()

print("Script started successfully!")

import base64
import random
import asyncio
from telethon import TelegramClient, events, functions, types
from telethon.errors import FloodWaitError, RPCError

# ---------------------------
#              ADD ID 
# ---------------------------
API_ID = ADD API ID
# ---------------------------
#      ADD API HASH
# ---------------------------
API_HASH = "ADD API HASH"
# ---------------------------
#      ADD SESSION
# ---------------------------
SESSION = "ADD SESSION"
# ---------------------------
#   ADD BOTS USER
# ---------------------------
ADD_BOTS_LIST = [
    "BOT_USERNAME", #1
    "BOT_USERNAME", #2
    "BOT_USERNAME", #3
    "BOT_USERNAME", #4
    "BOT_USERNAME", #5
    "BOT_USERNAME", #6
    "BOT_USERNAME", #7
    "BOT_USERNAME", #8
    "BOT_USERNAME", #9
    "BOT_USERNAME", #10
]
# ---------------------------
#          REPLY LIST
# ---------------------------
RAID_LIST = [
    "𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ !! 🪽 𝐊ᴏ 𝐁ᴀᴀᴘ 𝐁ᴀɴᴀ 𝐋ᴇ 𝐑ᴀɴᴅɪ 𝐊ᴇ  𝐁ᴀᴄʜᴇ",
    "𝐌ᴜᴊʜᴇ 𝐏ᴀᴘᴀ  𝐁ᴏʟ 𝐑ᴀɴᴅɪ 🤣",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐂ʜᴜᴅᴡᴀ 𝐋ᴇ 𝐘ᴀʜᴀ 😀",
    "𝐑ʀ 𝐊ᴀʀ 𝐑ᴀɴᴅɪ 𝐊ᴇ 𝐁ᴀᴄʜᴇ 😃",
    "𝐌ᴇʀᴇ 𝐒ᴇ 𝐌ᴀᴀ 𝐂ʜ𝐮ᴅᴡᴀ 𝐋ᴇ 𝐒ʟɪᴅᴇ 𝐊ᴀʀ 𝐊ᴇ !!",
    "𝐘ᴀʜᴀ 𝐂ʜᴜᴅ 𝐑ᴀɴᴅɪ 𝐊ᴇ 𝐁ᴀᴄʜᴇ 😃",
    "𝐓ᴇʀɪ 𝐁ʜᴇɴ 𝐂ʜ𝐮ᴅ 𝐊ᴇ 𝐌ᴀʀ 𝐆ʏɪ?",
    "𝐌ᴀᴀ 𝐂ʜ𝐝ᴡᴀ 𝐋ᴇ 𝐓ᴇʀɪ 🤣",
    "𝑯𝒂𝒘𝒂𝒃𝒂𝒂𝒛𝒊 𝒌𝒂𝒓 𝒇𝒂𝒎𝒆 𝒎𝒊𝒍𝒆 𝒈𝒂!",
    "𝐓𝐦𝐤𝐜 𝐎𝐤",
    "𝐓𝐞𝐫𝐢 𝐦𝐚𝐚 150𝐫𝐬 𝐦𝐞 𝐝𝐞𝐭𝐢 𝐡𝐚𝐢 😃",
    "𝑺𝒍𝒊𝒅𝒆 𝒌𝒂𝒓 𝒎𝒂𝒅𝒓𝒄𝒉𝒐𝒅!",
    "𝑪𝒉𝒖𝒅 𝒐𝒏𝒍𝒊𝒏𝒆 𝒇𝒚𝒕𝒓!",
    "𝑩𝒉𝒂𝒘 𝒅𝒖 𝒓𝒓 𝒘𝒉𝒚 𝑹𝒂𝒏𝒅𝒊?",
    "𝑳𝒐𝒍 𝒂𝒊𝒔𝒆 𝒓𝒐𝒚𝒆 𝒈𝒂 😀",
    "𝑹𝒐 𝑹𝒐 𝑹𝒐 𝒕𝒆𝒓𝒊 𝒎𝒂𝒂 𝒕𝒐𝒉 𝒄𝒉𝒖𝒅 𝒌𝒊 𝒉𝒂𝒔𝒉 𝒓𝒉𝒊 😃",
    "𝐂𝐡𝐮𝐝 𝐠𝐚𝐫𝐞𝐞𝐛!",
    "𝐌𝐤𝐜 𝐧𝐨 𝐛𝐡𝐚𝐰 𝐭𝐚𝐭𝐭𝐞!",
    "𝐋𝐨𝐥 𝐜𝐡𝐮𝐝 𝐤𝐢 𝐫𝐨 𝐫𝐡𝐚 𝐚𝐛𝐡 𝐡𝐚𝐰𝐚𝐛𝐚𝐚𝐳 🤣",
    "𝐀𝐰𝐰 𝐑𝐚𝐧𝐝𝐢 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚 𝐭𝐨𝐡 𝐜𝐡𝐮𝐝 𝐠𝐲𝐢!",
    "𝑩𝒐𝒉𝒐𝒕 𝒄𝒉𝒖𝒅𝒊 𝒕𝒉𝒊 𝑻𝒆𝒓𝒊 𝒎𝒂𝒂 𝒓𝒂𝒂𝒕 𝒌𝒐 𝒎𝒆𝒓𝒆 𝒔𝒆 😀",
    "𝐔𝐬𝐞𝐫𝐛𝐨𝐭 𝐛𝐨𝐥𝐤𝐞 𝐫𝐨𝐲𝐞 𝐠𝐚 𝐚𝐛𝐡 𝐠𝐚𝐫𝐞𝐞𝐛 𝐤𝐢𝐝 𝐮𝐬𝐞 𝐤𝐚𝐫𝐧𝐞 𝐤𝐢 𝐚𝐮𝐤𝐚𝐚𝐭 𝐧𝐡𝐢 𝐭𝐨𝐡 𝐮𝐬𝐞𝐫𝐛𝐨𝐭 𝐛𝐨𝐥𝐞 𝐠𝐚!!"
]
# ---------------------------
#   RAID TRACKER LIST
# ---------------------------
RAID_MSG_IDS = []
RAID_USERS = []
RAID_DELAY = 1.0
# ---------------------------
#      CLONE MODE
# ---------------------------
MY_OLD_PFP = None
MY_OLD_NAME = ""
MY_OLD_BIO = ""
SPAM_ACTIVE = False

X_TEXT = base64.b64decode(
    "8J2QjuG0ocm04bSHyoAg4p6gIPCdkJjhtI/htJzwnZCR6pyx8J2QkuqcsSAhISDwn6q9"
).decode()
# ---------------------------
#      SPAM MODE
# ---------------------------
SPAM_ACTIVE = False
SPAM_SPEED = 0.5
SPAM_MSG_IDS = []    
# ---------------------------
#      Client Initialization
# ---------------------------
YoUrSsS = TelegramClient(SESSION, API_ID, API_HASH)


async def safe_edit(event, text):
    try:
        return await event.edit(text)
    except:
        return await event.reply(text)     
# ---------------------------
#COMMAND HANDLER
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.addbots(?: |$)(.*)", outgoing=True))
async def cmd_addbots(event):
    try:
        arg = event.pattern_match.group(1).strip()

        if not arg:
            return await safe_edit(event, "addbots <count>`")

        try:
            limit = int(arg)
        except ValueError:
            return await safe_edit(event, "𝐈ɴᴠᴀʟɪᴅ 𝐍ᴜᴍʙᴇʀ")

        if limit < 1:
            limit = 1
        if limit > len(ADD_BOTS_LIST):
            limit = len(ADD_BOTS_LIST)

        chat = await event.get_chat()
       
        try:
            perms = await YoUrSsS.get_permissions(event.chat_id, 'me')
            if not perms or not perms.is_admin:
                return await safe_edit(event, "𝐈 𝐌ᴜsᴛ 𝐁ᴇ 𝐀ᴅᴍɪɴ")
        except Exception:
            return await safe_edit(event, "𝐏ᴇʀᴍ 𝐄ʀʀ")

        status = await event.edit(f"𝐀ᴅᴅɪɴɢ `{limit}` 𝐁ᴏᴛs...")

        added = 0
        failed = 0
        already = 0

        for idx, bot_username in enumerate(ADD_BOTS_LIST[:limit], start=1):
            try:
                await status.edit(f"{idx}/{limit} → @{bot_username}")

                entity = await YoUrSsS.get_entity(bot_username)

                if isinstance(chat, types.Chat):
                    await YoUrSsS(functions.messages.AddChatUserRequest(
                        chat_id=chat.id,
                        user_id=entity,
                        fwd_limit=0
                    ))
                else:
                    await YoUrSsS(functions.channels.InviteToChannelRequest(
                        channel=event.chat_id,
                        users=[entity]
                    ))

                added += 1
                await asyncio.sleep(2.5)

            except FloodWaitError as fw:
                await status.edit(f"𝐅ʟᴏᴏᴅ ~ {fw.seconds}s")
                await asyncio.sleep(fw.seconds)

            except RPCError as e:
                err = str(e).lower()
                if "already" in err or "participant" in err or "member" in err:
                    already += 1
                else:
                    failed += 1
                    print("RPC ERROR:", e)
                await asyncio.sleep(1)

            except Exception as e:
                failed += 1
                print("GENERAL ERROR:", e)
                await asyncio.sleep(1)

        text = (
            " 𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ !! 𝐕16 𝐔𝐬𝐞𝐫\n"
            "━━━━━━━━━━━━━━━\n"
            f"`{added}` 𝐀ᴅᴅᴇᴅ ~\n"
            f"`{already}` 𝐀ʟʀᴇᴀᴅʏ ~\n"
            f"`{failed}` 𝐅ᴀɪʟᴇᴅ ~"
        )
        await status.edit(text)

    except Exception as e:
        await safe_edit(event, f"𝐀ᴅᴅ𝐁ᴏᴛs ~ {str(e)[:40]}")
# ---------------------------
#   MUTE COMMAND
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.mute$", outgoing=True))
async def cmd_mute(event):
    if not event.is_reply:
        return await safe_edit(event, ".𝐌ᴜᴛᴇ 𝐑ᴇᴘʟʏ 𝐎ɴ 𝐒ᴏᴍᴇᴏɴᴇ 𝐌sɢ ~")
    
    try:
        reply_msg = await event.get_reply_message()
        user_id = reply_msg.sender_id
        
       
        mute_rights = types.ChatBannedRights(
            until_date=None,
            view_messages=False,
            send_messages=True,
            send_media=True,
            send_stickers=True,
            send_gifs=True,
            send_games=True,
            send_inline=True,
            embed_links=True
        )
        
        await YoUrSsS(functions.channels.EditBannedRequest(
            channel=event.chat_id,
            participant=user_id,
            banned_rights=mute_rights
        ))
        await event.edit("🤐 𝐒ᴜᴄᴄᴇ𝘴𝘴ғᴜʟʟ𝘺 𝐌ᴜᴛᴇᴅ ~")
    except Exception as e:
        await safe_edit(event, f"𝐌ᴜᴛᴇ 𝐄ʀʀᴏʀ ~`{str(e)[:40]}`")

@YoUrSsS.on(events.NewMessage(pattern=r"^\.owr$", outgoing=True))
@YoUrSsS.on(events.NewMessage(pattern=r"^\.owr$", incoming=True))
async def cmd_owr_decode(event):
    try:
        
        await event.reply(X_TEXT)
    except Exception as e:
        print("OWR Command Error:", e)  
# ---------------------------
# UNMUTE COMMAND
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.unmute$", outgoing=True))
async def cmd_unmute(event):
    if not event.is_reply:
        return await safe_edit(event, ".𝐔ɴᴍᴜᴛᴇᴅ 𝐑ᴇᴘʟʏ 𝐎ɴ 𝐒ᴏᴍᴇᴏɴᴇ 𝐌sɢ ~")
    
    try:
        reply_msg = await event.get_reply_message()
        user_id = reply_msg.sender_id
             
        unmute_rights = types.ChatBannedRights(
            until_date=None,
            view_messages=False,
            send_messages=False, 
            send_media=False,
            send_stickers=False,
            send_gifs=False,
            send_games=False,
            send_inline=False,
            embed_links=False
        )
        
        await YoUrSsS(functions.channels.EditBannedRequest(
            channel=event.chat_id,
            participant=user_id,
            banned_rights=unmute_rights
        ))
        await event.edit("𝐒ᴜᴄᴄᴇ𝘴𝘴ғᴜʟʟ𝘺 𝐔ɴᴍᴜᴛᴇᴅ ~")
    except Exception as e:
        await safe_edit(event, f"❌ 𝐔ɴᴍᴜᴛᴇ 𝐄ʀʀᴏʀ ~ `{str(e)[:40]}`")
# ---------------------------
# SET RAID DELAY (.delay)
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.delay (2\.0|1\.[0-9]|0\.[8-9])$", outgoing=True))
async def cmd_set_raid_delay(event):
    global RAID_DELAY
    try:
        
        RAID_DELAY = float(event.pattern_match.group(1))
        await event.edit(f"𝐑ᴀɪᴅ 𝐃ᴇʟᴀʏ 𝐒ᴇᴛ 𝐭ᴏ: `{RAID_DELAY}` 𝐬ᴇᴄᴏɴᴅs!")
        await asyncio.sleep(1.5)
        await event.delete()
    except Exception as e:
        print("Delay Error:", e)
# ---------------------------
# RAID COMMAND (.raid)
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.raid$", outgoing=True))
async def cmd_read_raid(event):
    global RAID_USERS, RAID_MSG_IDS
    if not event.is_reply:
        return await safe_edit(event, ".𝐑ᴀɪᴅ 𝐑ᴇᴘʟʏ 𝐎ɴ 𝐒ᴏᴍᴇᴏɴᴇ 𝐌sɢ ~")
    
    try:
        reply_msg = await event.get_reply_message()
        target_id = reply_msg.sender_id
        chat_id = event.chat_id
        
        gc_target = (chat_id, target_id)
               
        if gc_target not in RAID_USERS:
            RAID_USERS.append(gc_target)
            
        random_raid = random.choice(RAID_LIST)
        sent_msg = await reply_msg.reply(random_raid)
        RAID_MSG_IDS.append(sent_msg.id)
              
        await event.delete()
        
    except Exception as e:
        print("𝐑ᴀɪᴅ 𝐄ʀʀᴏʀ ~", e)
# ---------------------------
# AUTOMATIC LISTENER
# ---------------------------
@YoUrSsS.on(events.NewMessage(incoming=True))
async def auto_raid_listener(event):
    global RAID_MSG_IDS, RAID_USERS, RAID_DELAY
    
    gc_target = (event.chat_id, event.sender_id)
    
    if gc_target in RAID_USERS:
        try:
            
            await asyncio.sleep(RAID_DELAY)
            
            random_raid = random.choice(RAID_LIST)
            sent_msg = await event.reply(random_raid)
            RAID_MSG_IDS.append(sent_msg.id)
        except Exception as e:
            print("Auto Raid Listener Error:", e)
# ---------------------------
# STOP RAID COMMAND (.unraid)
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.unraid$", outgoing=True))
async def cmd_unraid(event):
    global RAID_USERS
    try:
        chat_id = event.chat_id
        if event.is_reply:
            reply_msg = await event.get_reply_message()
            target_id = reply_msg.sender_id
            gc_target = (chat_id, target_id)
            
            if gc_target in RAID_USERS:
                RAID_USERS.remove(gc_target)
                await event.edit("𝐑ᴀɪᴅ 𝐒ᴛᴏᴘᴘᴇᴅ 𝐅ᴏʀ 𝐓ʜɪs 𝐔sᴇʀ ~")
            else:
                await event.edit("𝐓ʜɪs 𝐍ɪɢɢᴀ 𝐃ᴏᴇsɴ'ᴛ 𝐈ɴ 𝐋ɪsᴛ ~")
        else:
            RAID_USERS = [pair for pair in RAID_USERS if pair[0] != chat_id]
            await event.edit("𝐀ʟʟ 𝐀ᴄᴛɪᴠᴇ 𝐑ᴀɪᴅ 𝐒ᴛᴏᴘᴘᴇᴅ ~")
            
        await asyncio.sleep(2)
        await event.delete()
        
    except Exception as e:
        print("Unraid Error:", e)
# ---------------------------
# DELETE RAID ONLY (.delete)
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.delete$", outgoing=True))
async def cmd_delete_raid_only(event):
    global RAID_MSG_IDS, RAID_USERS
    try:
        chat_id = event.chat_id
        await event.delete()
                
        RAID_USERS = [pair for pair in RAID_USERS if pair[0] != chat_id]
        
        if not RAID_MSG_IDS:
            return
            
        await YoUrSsS.delete_messages(chat_id, RAID_MSG_IDS)
        RAID_MSG_IDS.clear()
                    
    except Exception as e:
        print("Raid Delete Error:", e)
# ---------------------------
# LOCK CHAT COMMAND
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.lock$", outgoing=True))
async def cmd_lock_chat(event):
    try:
        
        lock_rights = types.ChatBannedRights(
            until_date=None,
            send_messages=True,
            send_media=True,
            send_stickers=True,
            send_gifs=True,
            send_games=True,
            send_inline=True,
            embed_links=True
        )
        await YoUrSsS(functions.messages.EditChatDefaultBannedRightsRequest(
            peer=event.chat_id,
            banned_rights=lock_rights
        ))
        await event.edit("𝐆ʀᴏᴜᴘ 𝐂ʜᴀᴛ 𝐋ᴏᴄᴋᴇᴅ 𝐁ʏ 𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ 𝐕16 𝐔𝐬𝐞𝐫 !!")
    except Exception as e:
        await safe_edit(event, f"𝐋ᴏᴄᴋ 𝐄ʀʀᴏʀ ~ `{str(e)[:40]}`")
# ---------------------------
#UNLOCK CHAT COMMAND
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.unlock$", outgoing=True))
async def cmd_unlock_chat(event):
    try:
        
        unlock_rights = types.ChatBannedRights(
            until_date=None,
            send_messages=False,
            send_media=False,
            send_stickers=False,
            send_gifs=False,
            send_games=False,
            send_inline=False,
            embed_links=False
        )
        await YoUrSsS(functions.messages.EditChatDefaultBannedRightsRequest(
            peer=event.chat_id,
            banned_rights=unlock_rights
        ))
        await event.edit("𝐆ʀᴏᴜᴘ 𝐂ʜᴀᴛ 𝐔ɴʟᴏᴄᴋᴇᴅ 𝐁ʏ 𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ 𝐕16 𝐔𝐬𝐞𝐫 !!")
    except Exception as e:
        await safe_edit(event, f"𝐔ɴʟᴏᴄᴋ 𝐄ʀʀᴏʀ ~ `{str(e)[:40]}`")
# ---------------------------
# CLONE COMMAND
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.clone$", outgoing=True))
async def cmd_clone(event):
    global MY_OLD_PFP, MY_OLD_NAME, MY_OLD_BIO
    if not event.is_reply:
        return await safe_edit(event, ".𝐂ʟᴏɴᴇ 𝐑ᴇᴘʟʏ 𝐎ɴ 𝐒ᴏᴍᴇᴏɴᴇ 𝐌sɢ ~")
        
    try:
        await event.edit("𝐂ʟᴏɴɪɴɢ...")
        reply_msg = await event.get_reply_message()
        target = await YoUrSsS.get_entity(reply_msg.sender_id)
                
        me = await YoUrSsS.get_me()
        if not MY_OLD_NAME:
            MY_OLD_NAME = f"{me.first_name or ''} {me.last_name or ''}".strip()
            
            full_me = await YoUrSsS(functions.users.GetFullUserRequest(id=me.id))
            MY_OLD_BIO = full_me.full_user.about or ""
                   
            async for photo in YoUrSsS.iter_profile_photos('me', limit=1):
                MY_OLD_PFP = photo
                break
  
        target_full = await YoUrSsS(functions.users.GetFullUserRequest(id=target.id))
        target_bio = target_full.full_user.about or ""
        target_name = target.first_name or ""
        target_last = target.last_name or ""
        
        downloaded_pfp = await YoUrSsS.download_profile_photo(target.id, file="target_pfp.jpg")
        
        await YoUrSsS(functions.account.UpdateProfileRequest(
            first_name=target_name,
            last_name=target_last,
            about=target_bio
        ))
        
        if downloaded_pfp:
            await YoUrSsS(functions.photos.UploadProfilePhotoRequest(
                file=await YoUrSsS.upload_file(downloaded_pfp)
            ))
            
        await event.edit("𝐈ᴅᴇɴᴛɪᴛʏ  𝐂ʟᴏɴᴇᴅ  𝐒ᴜᴄᴄᴇ𝘴𝘴ғᴜʟʟ𝘺 ~")
        
    except Exception as e:
        await safe_edit(event, f"❌ 𝐂𝐥𝐨𝐧𝐞 𝐄𝐫𝐫𝐨𝐫: `{str(e)[:40]}`")
# ---------------------------
#UNCLONE COMMAND
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.unclone$", outgoing=True))
async def cmd_unclone(event):
    global MY_OLD_PFP, MY_OLD_NAME, MY_OLD_BIO
    if not MY_OLD_NAME:
        return await safe_edit(event, "𝐃ᴀᴛᴀ 𝐍ᴏᴛ 𝐀ᴠᴀɪʟᴀʙʟᴇ ~")
        
    try:
        await event.edit("𝐔ɴᴄʟᴏɴᴇ...")
              
        name_parts = MY_OLD_NAME.split(" ", 1)
        first_name = name_parts[0]
        last_name = name_parts[1] if len(name_parts) > 1 else ""
        
        await YoUrSsS(functions.account.UpdateProfileRequest(
            first_name=first_name,
            last_name=last_name,
            about=MY_OLD_BIO
        ))
                
        if MY_OLD_PFP:
            
            old_pfp_file = await YoUrSsS.download_media(MY_OLD_PFP, file="my_old_pfp.jpg")
            if old_pfp_file:
                await YoUrSsS(functions.photos.UploadProfilePhotoRequest(
                    file=await YoUrSsS.upload_file(old_pfp_file)
                ))
        
        await event.edit("𝐔ɴ𝐂ʟᴏɴᴇᴅ  𝐒ᴜᴄᴄᴇ𝘴𝘴ғᴜʟʟ𝘺 ~")
                
        MY_OLD_NAME = ""
        MY_OLD_BIO = ""
        MY_OLD_PFP = None
        
    except Exception as e:
        await safe_edit(event, f"❌ 𝐔𝐧𝐜𝐥𝐨𝐧𝐞 𝐄𝐫𝐫𝐨𝐫: `{str(e)[:40]}`")
# ---------------------------
#SET SPAM SPEED (.speed)
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.speed (1\.[0-5]|0\.[5-9])$", outgoing=True))
async def cmd_set_speed(event):
    global SPAM_SPEED
    try:
        SPAM_SPEED = float(event.pattern_match.group(1))
        await event.edit(f"𝐒ᴘᴀᴍ 𝐒ᴘᴇᴇᴅ 𝐒ᴇᴛ ~`{SPAM_SPEED}`")
        await asyncio.sleep(1.5)
        await event.delete()
    except Exception as e:
        print("Speed Error:", e)
# ---------------------------
#SPAM COMMAND
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.spam (.*)", outgoing=True))
async def cmd_spam(event):
    global SPAM_ACTIVE, SPAM_SPEED, SPAM_MSG_IDS
    spam_text = event.pattern_match.group(1).strip()
    
    if not spam_text:
        return await safe_edit(event, "𝐒ᴘᴀᴍ |𝐓ᴇxᴛ|")
        
    SPAM_ACTIVE = True
    chat_id = event.chat_id
    await event.delete() 
    
    while SPAM_ACTIVE:
        try:
            
            sent_msg = await YoUrSsS.send_message(chat_id, spam_text)
            
            SPAM_MSG_IDS.append(sent_msg.id)
                        
            await asyncio.sleep(SPAM_SPEED) 
        except Exception as e:
            print("Spam Error:", e)
            break
# ---------------------------
# UNSPAM & DELETE
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.unspam$", outgoing=True))
async def cmd_unspam(event):
    global SPAM_ACTIVE, SPAM_MSG_IDS
    try:
        chat_id = event.chat_id
        SPAM_ACTIVE = False 
                
        await event.delete()
        
        if not SPAM_MSG_IDS:
            return
                    
        await YoUrSsS.delete_messages(chat_id, SPAM_MSG_IDS)
               
        SPAM_MSG_IDS.clear()
        
    except Exception as e:
        print("Unspam/Delete Error:", e)              # ---------------------------
#   MENU COMMAND
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.menu$", outgoing=True))
async def cmd_menu(event):
    try:
        
        await event.delete()
        
        menu_text = (
    "╔═════════════════╗\n"
    "‎                 \n"
    "          𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ 𝐕16 𝐔sᴇʀ !!   \n"
    "                                                 \n"
    "‎╚═════════════════╝\n"
    "      .menu ~ 𝑆𝒉𝑜𝑤 𝑇𝒉𝑖𝑠 𝑀𝑒𝑛𝑢\n"
    "‎▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
    ".addbots ~ |𝐀𝐝𝐝 𝐛𝐨𝐭𝐬|\n"
    ".raid ~ |𝐑𝐞𝐩𝐥𝐲 𝐦𝐨𝐝𝐞|\n"
    ".unraid ~ 𝐒𝐭𝐨𝐩\n"
    ".delay ~ 𝐒𝐞𝐭 𝐫𝐚𝐢𝐝 𝐝𝐚𝐥𝐚𝐲\n"
    ".delete ~ 𝐝𝐞𝐥𝐞𝐭𝐞 𝐫𝐚𝐢𝐝 𝐦𝐬𝐠\n"
    ".spam ~ |𝐓𝐞𝐱𝐭|\n"
    ".unspam ~ 𝐒𝐭𝐨𝐩\n"
    ".speed ~ 𝐒𝐞𝐭 𝐬𝐩𝐚𝐦 𝐝𝐞𝐥𝐚𝐲\n"
    ".group ~ |𝐂𝐫𝐞𝐚𝐭𝐞 𝐆𝐫𝐨𝐮𝐩𝐬|\n"
    ".clone ~ 𝕮𝖑𝖔𝖓𝖊\n"
    ".unclone ~ 𝖀𝖓𝖈𝖑ο𝖓𝖊\n"
    ".mute ~ 𝐦𝐮𝐭𝐞 𝐮𝐬𝐞𝐫\n"
    ".unmute ~ 𝐔𝐧𝐦𝐮𝐭𝐞 𝐮𝐬𝐞𝐫\n"
    ".lock ~  𝐋𝐨𝐜𝐤 𝐠𝐫𝐨𝐮𝐩\n"
    ".unlock ~ 𝐔𝐧𝐥𝐨𝐜𝐤 𝐠𝐫𝐨𝐮𝐩               \n"
    "‎▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
    "╔═════════════════╗\n"
    "\n"
    "          𝐅ᴇᴀʀ𝐎ғ𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ !! 🪽\n"
    "\n"
    "╚═════════════════╝"
)
             
        await YoUrSsS.send_message(event.chat_id, menu_text)
        
    except Exception as e:
        print("Menu Error:", e)
# -------------------------
#  GROUP CREATOR
# -------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.group(?:\s+(\d+))?$", outgoing=True))
async def cmd_group_creator(event):
    try:
        input_count = event.pattern_match.group(1)

        if not input_count:
            await event.edit(".𝐆c ~ |𝐍ᴜᴍʙᴇʀ|")
            return

        count = int(input_count)

        if count > 30:
            await event.edit("𝐎ɴʟʏ |30| 𝐆ʀᴏᴜᴘ's 𝐈ɴ 𝐎ɴᴇ 𝐓ɪᴍᴇ")
            return

        await event.edit("𝐆ʀᴏᴜᴘ 𝐂ʀᴇᴀᴛɪᴏɴ's 𝐎ɴ")

        created_count = 0

        from telethon.tl.functions.channels import CreateChannelRequest

        for _ in range(count):
            try:
                group_title = "𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ !! 🪽"

                await YoUrSsS(CreateChannelRequest(
                    title=group_title,
                    about="𝐆ʀᴏᴜᴘ 𝐂ʀᴇᴀᴛᴇᴅ 𝐁ʏ 𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ !! 🪽",
                    megagroup=True
                ))

                created_count += 1
                await asyncio.sleep(2.5)

            except Exception as chat_err:
                print(f"Failed to create group: {chat_err}")

                if "FloodWaitError" in str(chat_err):
                    await event.respond("Telegram Limit Hit!")
                    break

                continue

        await event.respond(
            f"𝐆ʀᴏᴜᴘ's 𝐂ʀᴇᴀᴛᴇᴅ 𝐒ᴜᴄᴄᴇssғᴜʟʟʏ {created_count}\n"
            f"𝐍ᴀᴍᴇ : 𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ !! 🪽"
        )

    except Exception as e:
        print("Group Creator Error:", e)

        try:
            await event.edit("𝐒ᴇʀᴠᴇʀ 𝐄ʀʀᴏʀ ~")
        except Exception:
            pass        
# ---------------------------
#  DOT TRIGGER MODE
# ---------------------------
@YoUrSsS.on(events.NewMessage(pattern=r"^\.menu$", incoming=True))
async def cmd_dot_trigger(event):
    try:
        
        await event.reply("𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ !! 🪽 𝐊ᴏ 𝐁ᴀᴀᴘ 𝐁ᴀɴᴀ 𝐋ᴇ 𝐑ᴀɴᴅɪ 𝐊ᴇ  𝐁ᴀᴄʜᴇ ~")
    except Exception as e:
        print("Dot Trigger Error:", e)          
# ---------------------------
#                 START 
# ---------------------------
print("𝐘ᴏᴜ𝐑ꜱ𝐒ꜱ  𝐕16 𝐔sᴇʀ !!")
YoUrSsS.start()
print("𝐔sᴇʀ 𝐁ᴏᴛs 𝐎ɴʟɪɴᴇ")
YoUrSsS.run_until_disconnected()