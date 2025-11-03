import discord
from discord.ext import commands
from discord import Intents
from typing import Callable
from secret import REGISTERED_SERVERS as registered_servers
from secret import TOKEN as token

intents: Intents = discord.Intents.default()
intents.message_content = True

bot: commands.Bot = commands.Bot(command_prefix="!", intents=intents)

memory: dict[str, dict[str, int | list[dict[str, list[discord.Message]]]]] = {}

deleted_messages: dict[str, list[str] ] = {}

def user_can_send_message_channel(userid: int, channel: discord.TextChannel) -> bool:

    perms_method: Callable[[discord.Member | discord.Role], discord.Permissions] = channel.permissions_for
    api_method: Callable[[int], discord.Member|None] = channel.guild.get_member
   
    if type(perms_method) is not callable:
        return False
    
    user: discord.Member | None = api_method(userid)

    if user is None:
        return False

    permissions: discord.Permissions = perms_method(user) 

    return permissions.send_messages

@bot.event
async def on_ready() -> None:
    print(f'{bot.user} has connected to Discord!')

@bot.command()
async def ping(ctx) -> None:
    await ctx.send('pong')

@bot.slash_command(name="setup", description="Bot Setup", guild_ids=registered_servers)
async def setup(ctx, limit: int) -> None:
    for key in registered_servers:
        kmemory: dict[str, int | list[dict[str, list[discord.Message]]]] = dict()

        kmemory['limit'] = limit
        kmemory[str(ctx.guild.id)] = []
        
        size = 0

        for channel in ctx.guild.text_channels: 
            v = kmemory[str(ctx.guild.id)]
            if type (v) is list:
                v.append({
                    "channel_id": channel.id,
                    "messages": []
                })
            size += 1
        for channel in ctx.guild.voice_channels: 
            v = kmemory[str(ctx.guild.id)]
            if type (v) is list:
                v.append({
                    "channel_id": channel.id,
                    "messages": []
                })

            size += 1

        kmemory['size'] = size
        memory[key] = kmemory

        await ctx.respond(f"Server setup complete with limit {limit}.")

@bot.event
async def on_message(message: discord.Message) -> None:
    if not bot.user:
        raise Exception("Bot user is not defined")

    if message.author.id == bot.user.id:
        return
   
    guild_id: str = str(message.guild.id if message.guild else "")

    if not guild_id:
        raise Exception("Guild ID is not defined")
    
    if guild_id not in memory:
        return

    if guild_id not in deleted_messages:
        deleted_messages[guild_id] = [] 

    if message.content in deleted_messages[guild_id]: await message.delete()

    limit: int | list = memory[guild_id]['limit']
    if type(limit) is not int:
        memory[guild_id]['limit'] = 5
        limit = 5
    channels_data: list[dict[str, list]] | int = memory[guild_id][guild_id]
    if type(channels_data) is not list:
        return
    
    yank = True 
    
    duplicated: list[discord.Message] = [message]
    
    size = 0

    for channel_data in channels_data:
        if bot.get_channel(channel_data['channel_id']).permissions_for(message.author).send_messages: # type: ignore
            size += 1
            if channel_data['channel_id'] != message.channel.id:
                for mgs in channel_data['messages']:
                    if mgs.content == message.content:
                        duplicated.append(mgs)
                        yank = True
                        break
                    else:
                        yank = False 
            else:
                channel_data['messages'].append( message)
                if len(channel_data['messages']) > limit:
                    channel_data['messages'].pop(0)
    if yank:
        if len(duplicated) < size:
            duplicated = []
        else:
            while duplicated:
                try:
                    message = duplicated.pop()
                    await message.delete()

                except Exception as e:
                    print(f"Error deleting message: {e}")

    await bot.process_commands(message)

bot.run(token)
