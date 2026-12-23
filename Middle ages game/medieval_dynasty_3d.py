import random
from ursina import *
from ursina.shaders import lit_with_shadows_shader

app = Ursina()
Sky()
Entity.default_shader = lit_with_shadows_shader

sun = DirectionalLight(shadows=True)
sun.look_at(Vec3(1, -1, -1))

ground = Entity(
    model='plane',
    scale=(30, 1, 30),
    texture='grass',
    texture_scale=(15, 15),
    collider='box',
)

fire = Entity(
    model='cube',
    color=color.orange,
    scale=(0.8, 0.4, 0.8),
    position=(0, 0.2, 3),
)

player = Entity(
    model='cube', color=color.azure, scale=(1, 2, 1), position=(0, 1, 0)
)
Entity(
    parent=player,
    model='sphere',
    color=color.peach,
    scale=(0.7, 0.35, 0.7),
    y=0.65,
)

wood = 0
food = 10
stamina = 100
stamina_bar = Entity(
    parent=camera.ui,
    model='quad',
    color=color.azure,
    scale=(0.4, 0.03),
    position=(-0.65, 0.38),
)

bushes = []
for _ in range(10):
  b = Entity(
      model='sphere',
      color=color.magenta,
      scale=(1.2, 0.9, 1.2),
      position=(random.randint(-12, 12), 0.45, random.randint(-12, 12)),
  )
  bushes.append(b)

trees = []
for _ in range(15):
  t = Entity(
      model='cube',
      color=color.brown,
      scale=(0.5, 2, 0.5),
      position=(random.randint(-12, 12), 1, random.randint(-12, 12)),
  )
  Entity(parent=t, model='sphere', color=color.green, scale=(4, 1.4, 4), y=0.7)
  trees.append(t)

GRID_SIZE = 2
houses = {}
villagers = []
seasons = [
    ('Spring', color.green),
    ('Summer', color.lime),
    ('Autumn', color.orange),
    ('Winter', color.white),
]
season_idx = 0
hud = Text(text='', position=(-0.85, 0.45), scale=1.5, background=True)

camera.position = (0, 6, -9)
camera.rotation_x = 25
scene.fog_color = color.rgb(180, 200, 220)
scene.fog_density = 0.005


def input(key):
  global wood, food, season_idx

  if key == 'space':
    for t in trees[:]:
      if distance(player.position, t.position) < 4:
        destroy(t)
        trees.remove(t)
        wood += 5
        break

  if key == 'e':
    for b in bushes[:]:
      if distance(player.position, b.position) < 3:
        destroy(b)
        bushes.remove(b)
        food += 5
        break

  if key == 'left mouse down' and mouse.hovered_entity == ground:
    hit_x, _, hit_z = mouse.world_point
    gx = round(hit_x / GRID_SIZE) * GRID_SIZE
    gz = round(hit_z / GRID_SIZE) * GRID_SIZE
    if wood >= 10 and (gx, gz) not in houses:
      wood -= 10
      h = Entity(
          model='cube',
          texture='brick',
          texture_scale=(2, 2),
          scale=(1.8, 1.4, 1.8),
          position=(gx, 0.7, gz),
      )
      Entity(
          parent=h,
          model='cube',
          texture='brick',
          color=color.brown,
          texture_scale=(3, 3),
          scale=(1.1, 0.6, 1.1),
          y=0.7,
          rotation_y=45,
      )
      houses[(gx, gz)] = h

      v = Entity(
          model='cube',
          color=color.orange,
          scale=(0.8, 1.6, 0.8),
          position=(gx, 0.8, gz),
      )
      Entity(
          parent=v,
          model='sphere',
          color=color.peach,
          scale=(0.7, 0.35, 0.7),
          y=0.65,
      )
      v.target = Vec3(random.randint(-12, 12), 0.8, random.randint(-12, 12))
      villagers.append(v)

  if key == 'enter':
    season_idx = (season_idx + 1) % 4
    ground.color = seasons[season_idx][1]


def update():
  global stamina

  sprinting = held_keys['shift'] and stamina > 0
  speed = 9 if sprinting else 5
  stamina = clamp(stamina + (-25 if sprinting else 15) * time.dt, 0, 100)
  stamina_bar.scale_x = 0.4 * (stamina / 100)

  move = Vec3(
      held_keys['d'] - held_keys['a'], 0, held_keys['w'] - held_keys['s']
  )
  if move.length() > 0:
    player.position += move.normalized() * speed * time.dt
    player.look_at(player.position + move)

  camera.position = lerp(
      camera.position, player.position + Vec3(0, 6, -9), 4 * time.dt
  )

  hud.text = (
      f'Season: {seasons[season_idx][0]}  |  Wood: {wood}  |  Food: {food} '
      f' |  Houses: {len(houses)}'
  )

  for v in villagers:
    direction = (v.target - v.position).normalized()
    v.position += direction * 2 * time.dt
    v.look_at(v.target)
    if distance(v.position, v.target) < 0.3:
      v.target = Vec3(random.randint(-12, 12), 0.8, random.randint(-12, 12))


app.run()