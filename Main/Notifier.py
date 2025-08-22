from discord_webhook import DiscordWebhook, DiscordEmbed
import os

#Variables
disc_webhook = "placeholder" 
test_image = "C:/Users/Savag/Downloads/Clover-Retribution-Devil-Head-Character.jpg"

#Created Webhook
webhook = DiscordWebhook(
    url=disc_webhook,
    username="Clover",
    #content="Fabiox I'm going to harvest your organs and sell them on ebay"
    )

with open(test_image, "rb") as f:
    img_bytes = f.read()


filename = "Fabiox.jpg"
webhook.add_file(file=img_bytes, filename=filename)

#Embed
embed = DiscordEmbed(
    title="Event Detected",
    description="Lets pretend a rift spawned",
    color="4A1FC2"
)
embed.set_timestamp()
embed.set_image(url=f"attachment://{filename}")

embed.add_embed_field(name="Devil Rift :imp: ", value="Amount spawned: 1", inline=True)
embed.add_embed_field(name="Grassland Warrior :crossed_swords: ", value="Amount spawned: 6", inline=True)
embed.add_embed_field(name="Khamsin :hourglass_flowing_sand:", value="Amount spawned: 3", inline=True)
embed.add_embed_field(name="Mana Wisps :cyclone: ", value="Amount spawned: 17", inline=True)
embed.add_embed_field(name="Spirit Rift :cross:  ", value="Amount spawned: 0", inline=True)
embed.add_embed_field(name="Bandit Leader", value="We dont care fr", inline=True)


webhook.add_embed(embed)
resp = webhook.execute()
print(resp.status_code)