# Unreal and Unity source download and local-build check

101 of the 108 engine entries currently have a dedicated public GitHub repository. The remaining seven full Unity source archives were inspected and their dedicated transfers are deferred at the owner's request. Use **Code → Download ZIP**, extract the archive, and follow the repository's editor setup notes. Match the version in the Unreal descriptor or Unity ProjectVersion.txt; native Unreal modules also need the supported platform compiler.

## Result

- 97 existing repositories contain a relevant editor project and saved scene; seven additional Unity source archives have that structure and await their dedicated uploads.
- Island Explorer and Key Hunt have incomplete original source/content.
- Material Workshop and Monkey Shrine Environment contain importable assets without their own prepared runnable maps. Monkey Shrine's download also contains separate lighting examples.
- World Sandbox and Advanced Combat Systems require external plugins that are not bundled.
- Battle Royale includes its exact original UnrealHx plugin and requires the documented Haxe toolchain.

This was a source/configuration check. No clean Unity or Unreal editor compilation, Play test, or packaged build was executed. File presence is not a guarantee of a successful build, and backend/networked features may require additional setup.

## Repairs completed

Restored full original Unity source for Living Ecosystem and Neon Rider; restored Creek Landscape's real assets and release-asset restoration; restored the pinned UnrealHx plugin; repaired the racing project's descriptor, startup map and actual Blueprint input mappings; removed an unused absent native-module reference from RPG Adventure; and corrected editor entry points in multi-project downloads. Original source notices and licenses remain with the files.

## Per-project inventory

| Project | Dedicated source repository | Editor version | Project to open | Result | Requirements or limitation |
|---|---|---|---|---|---|
| Castle & Landscape Worlds | [Castle-Landscape-Worlds](https://github.com/Ishmael366/Castle-Landscape-Worlds) | Unreal 5.8 | `CastleAssets/CastleAssets.uproject; IntroUnrealProject/IntroUnrealProject.uproject` | Project structure checked |  |
| 3D Platform Adventure | [3D-Platform-Adventure](https://github.com/Ishmael366/3D-Platform-Adventure) | Unreal 5.3 | `MyPlatformer/MyPlatformer.uproject` | Project structure checked |  |
| First-Person Foundations | [Unreal-First-Person-Foundations](https://github.com/Ishmael366/Unreal-First-Person-Foundations) | Unreal 5.2 | `FPSgame/FirstPersonTemplate/FirstPersonTemplate.uproject` | Project structure checked |  |
| First-Person Shooter | [First-Person-Shooter](https://github.com/Ishmael366/First-Person-Shooter) | Unreal 4.26 | `FPSTutotial.uproject` | Project structure checked |  |
| Forest Environment | [Unreal-Environment-Practice](https://github.com/Ishmael366/Unreal-Environment-Practice) | Unreal 5.3 | `MyProject/MyProject.uproject; PracticeProject/PracticeProject.uproject` | Project structure checked |  |
| OhScrepler | [OhScrepler](https://github.com/Ishmael366/OhScrepler) | Unreal 5.8 | `OhScrepler.uproject` | Project structure checked |  |
| Two Steps Sideways, One Step Back | [Two-Steps-Sideways-One-Step-Back](https://github.com/Ishmael366/Two-Steps-Sideways-One-Step-Back) | Unreal 4.27 | `FugBeature.uproject` | Project structure checked |  |
| Creek Landscape | [Unreal-Creek-Landscape](https://github.com/Ishmael366/Unreal-Creek-Landscape) | Unreal 4.26 | `CreekLandscape.uproject` | Project structure checked |  Run restore_assets.py to retrieve 8 original release assets; download links were checked. |
| Creek Environment | [Unreal-Creek-Environment](https://github.com/Ishmael366/Unreal-Creek-Environment) | Unreal 5.0 | `MyWorld_Sveta.uproject` | Project structure checked |  |
| Castle & Lighting World | [Castle-Lighting-World](https://github.com/Ishmael366/Castle-Lighting-World) | Unreal 5.4 | `SenseiTutorialYT.uproject` | Project structure checked |  |
| Modular Castle Worlds | [Modular-Castle-Worlds](https://github.com/Ishmael366/Modular-Castle-Worlds) | Unreal 5.5 | `ModularCastle.uproject` | Project structure checked |  |
| Landscape & Material Worlds | [Unreal-Landscape-Materials](https://github.com/Ishmael366/Unreal-Landscape-Materials) | Unreal 5.3 | `us_landscape_2023.uproject` | Project structure checked |  |
| Rockfall Arena | [Rockfall-Arena](https://github.com/Ishmael366/Rockfall-Arena) | Unreal 5.4 | `Rocks.uproject` | Project structure checked |  |
| Target Arena | [Target-Arena](https://github.com/Ishmael366/Target-Arena) | Unreal 5.5 | `TargetPracticeGame.uproject` | Project structure checked |  |
| Island Explorer | [Island-Explorer](https://github.com/Ishmael366/Island-Explorer) | Unreal 5.1 | `See repository setup notes` | Incomplete source | Missing the original Content folder, gameplay map and Blueprint implementation. |
| World Explorer | [World-Explorer](https://github.com/Ishmael366/World-Explorer) | Unreal 4.20 | `UnrealFiles/UE4Tutorial/UE4Tutorial.uproject` | Project structure checked |  |
| Key Hunt | [Key-Hunt](https://github.com/Ishmael366/Key-Hunt) | Unreal 5.4 | `See repository setup notes` | Incomplete source | Original gameplay map and a complete content/dependency layout are absent; only partial assets and menu/end maps were supplied. |
| Battle Royale | [Battle-Royale](https://github.com/Ishmael366/Battle-Royale) | Unreal 4.22 | `BattleRoyale.uproject` | Structure checked; toolchain setup | Original UnrealHx plugin is now included. The documented Haxe/hxcpp/hxcs and Unreal 4.22.3 native toolchain are still required. |
| Car Racing Game | [Car-Racing-Game](https://github.com/Ishmael366/Car-Racing-Game) | Unreal 5.0 | `CarRacingGame.uproject` | Project structure checked |  |
| RPG Adventure | [RPG-Adventure](https://github.com/Ishmael366/RPG-Adventure) | Unreal 4.24 | `RPGProject/RPGProject.uproject` | Project structure checked |  |
| First-Person Combat | [First-Person-Combat](https://github.com/Ishmael366/First-Person-Combat) | Unreal 4.27 | `FPS1.uproject` | Project structure checked |  |
| Side Runner | [Side-Runner](https://github.com/Ishmael366/Side-Runner) | Unreal 4.27 | `SideRunnerCPP.uproject` | Project structure checked |  |
| World Sandbox | [World-Sandbox](https://github.com/Ishmael366/World-Sandbox) | Unreal 5.6 | `ue5_tutorial.uproject` | Structure checked; plugins required | Not bundled: LowEntryExtStdLib. |
| Runner Game | [Unreal-Runner-Game](https://github.com/Ishmael366/Unreal-Runner-Game) | Unreal 4.26 | `HW_BenMustafa/HW_BenMustafa.uproject` | Project structure checked |  |
| World & Lighting | [World-Lighting](https://github.com/Ishmael366/World-Lighting) | Unreal 5.0 | `MyProject/MyProject.uproject` | Project structure checked |  |
| Target Game | [Unreal-Target-Game](https://github.com/Ishmael366/Unreal-Target-Game) | Unreal 5.3 | `slow_is_smooth.uproject` | Project structure checked |  |
| AI Playground | [AI-Playground](https://github.com/Ishmael366/AI-Playground) | Unreal 5.8 | `GameAIAssets.uproject` | Project structure checked |  |
| Axe Throw & Recall | [Unreal-Leviathan-Axe](https://github.com/Ishmael366/Unreal-Leviathan-Axe) | Unreal 4.24 | `KratosAxe_System.uproject` | Project structure checked |  Run restore_assets.py to retrieve 1 original release assets; download links were checked. |
| Compass & Radar | [Unreal-Compass-Radar](https://github.com/Ishmael366/Unreal-Compass-Radar) | Unreal 4.21 | `Test_SistemaBrujula.uproject` | Project structure checked |  |
| Target Practice | [Unreal-Target-Practice](https://github.com/Ishmael366/Unreal-Target-Practice) | Unreal 5.3 | `slow_is_smooth.uproject` | Project structure checked |  |
| Ninja | [Ninja](https://github.com/Ishmael366/Ninja) | Unreal 4.27 | `Ninja/game1.uproject` | Project structure checked |  |
| Side Scroller | [Side-Scroller](https://github.com/Ishmael366/Side-Scroller) | Unreal 5.5 | `SideScrollerBP.uproject` | Project structure checked |  |
| SoulConstruct | [SoulConstruct](https://github.com/Ishmael366/SoulConstruct) | Unreal 5.5 | `SideScrollerBP.uproject` | Project structure checked |  Run restore_assets.py to retrieve 66 original release assets; download links were checked. |
| Unreal Playground | [Unreal-Playground](https://github.com/Ishmael366/Unreal-Playground) | Unreal 5.0EA | `FirstGame.uproject` | Project structure checked |  |
| Advanced Combat Systems | [Advanced-Combat-Systems](https://github.com/Ishmael366/Advanced-Combat-Systems) | Unreal 4.26 | `AGREXport.uproject` | Structure checked; plugins required | Not bundled: AutoSizeComments, EasyBallistics, ElectronicNodes, GraphFormatter, LowEntryExtStdLib, PhysicalLayout, PowerIK, Prefabricator, RLPlugin. |
| Action RPG | [Action-RPG](https://github.com/Ishmael366/Action-RPG) | Unreal 4.25 | `ActRPG_AstrumSensei.uproject` | Project structure checked |  |
| Turn-Based RPG | [Turn-Based-RPG](https://github.com/Ishmael366/Turn-Based-RPG) | Unreal 5.0 | `JRPGTutorial.uproject` | Project structure checked |  |
| Material Workshop | [Material-Workshop](https://github.com/Ishmael366/Material-Workshop) | Unreal 5.5 | `See repository setup notes` | Importable asset pack | FBX models are provided; a prepared Unreal map/application is not. Import the models and create/save a level before packaging. |
| Monkey Shrine Environment | [Monkey-Shrine-Environment](https://github.com/Ishmael366/Monkey-Shrine-Environment) | Unreal 5.0 | `UE5LightingProject/UE5LightingProject.uproject` | Importable asset pack | The MonkeyShrineAssets project contains the shrine model/material assets but no shrine map. UE5LightingProject contains separate lighting example maps. |
| Lighting Workshop | [Lighting-Workshop](https://github.com/Ishmael366/Lighting-Workshop) | Unreal 5.0 | `UE5LightingProject/UE5LightingProject.uproject` | Project structure checked |  |
| Wind Meadow | [Wind-Meadow](https://github.com/Ishmael366/Wind-Meadow) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| Forest Survival | [Forest-Survival](https://github.com/Ishmael366/Forest-Survival) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| Silent Extraction | [Silent-Extraction](https://github.com/Ishmael366/Silent-Extraction) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| Archive Escape | [Archive-Escape](https://github.com/Ishmael366/Archive-Escape) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| Sky Island Trail | [Sky-Island-Trail](https://github.com/Ishmael366/Sky-Island-Trail) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| Facility Breach | [Facility-Breach](https://github.com/Ishmael366/Facility-Breach) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| Shield Arena | [Shield-Arena](https://github.com/Ishmael366/Shield-Arena) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| Neon Vault | [Neon-Vault](https://github.com/Ishmael366/Neon-Vault) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| Shrine Path | [Shrine-Path](https://github.com/Ishmael366/Shrine-Path) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| LAN Arena | [LAN-Arena](https://github.com/Ishmael366/LAN-Arena) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| Castle Relics | [Castle-Relics](https://github.com/Ishmael366/Castle-Relics) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| Sunlit Side Runner | [Sunlit-Side-Runner](https://github.com/Ishmael366/Sunlit-Side-Runner) | Unity 2021.3.33f1 | `.` | Project structure checked |  |
| MOBA Character Systems | [MOBA-Character-Systems](https://github.com/Ishmael366/MOBA-Character-Systems) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Mad Doctor Shooter | [Mad-Doctor-Shooter](https://github.com/Ishmael366/Mad-Doctor-Shooter) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Guess the Number | [Guess-the-Number](https://github.com/Ishmael366/Guess-the-Number) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Hangman | [Hangman](https://github.com/Ishmael366/Hangman) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Asteroids Flight | [Asteroids-Flight](https://github.com/Ishmael366/Asteroids-Flight) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Village and Dungeons | [Village-and-Dungeons](https://github.com/Ishmael366/Village-and-Dungeons) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Top-Down Adventure | [Top-Down-Adventure](https://github.com/Ishmael366/Top-Down-Adventure) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| 2D Platformer | [2D-Platformer](https://github.com/Ishmael366/2D-Platformer) | Unity 2022.3.62f3 | `.` | Project structure checked |  |
| Bullet Hell | [Bullet-Hell](https://github.com/Ishmael366/Bullet-Hell) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Metroidvania | [Metroidvania](https://github.com/Ishmael366/Metroidvania) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Monster RPG | [Monster-RPG](https://github.com/Ishmael366/Monster-RPG) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Brick Breaker | [Brick-Breaker](https://github.com/Ishmael366/Brick-Breaker) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Bird Launcher | [Bird-Launcher](https://github.com/Ishmael366/Bird-Launcher) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Infinite Runner | [Infinite-Runner](https://github.com/Ishmael366/Infinite-Runner) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Jump and Gems | [Jump-and-Gems](https://github.com/Ishmael366/Jump-and-Gems) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Forest Survival Shooter | [Forest-Survival-Shooter](https://github.com/Ishmael366/Forest-Survival-Shooter) | Unity 2018.2.6f1 | `complete_project/` | Project structure checked |  |
| First Person Adventure | [First-Person-Adventure](https://github.com/Ishmael366/First-Person-Adventure) | Unity 2022.3.62f3 | `.` | Project structure checked |  |
| Terrain Worlds | [Terrain-Worlds](https://github.com/Ishmael366/Terrain-Worlds) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| The Silence Forest | [The-Silence-Forest](https://github.com/Ishmael366/The-Silence-Forest) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Survival Horror | [Survival-Horror](https://github.com/Ishmael366/Survival-Horror) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Reflect | [Reflect](https://github.com/Ishmael366/Reflect) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Boss Fight Arena | [Boss-Fight-Arena](https://github.com/Ishmael366/Boss-Fight-Arena) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Tower Defense | [Tower-Defense-Unity](https://github.com/Ishmael366/Tower-Defense-Unity) | Unity 2022.3.62f3 | `.` | Project structure checked |  |
| 3D Chess | [Chess-Unity](https://github.com/Ishmael366/Chess-Unity) | Unity 2022.3.62f3 | `.` | Project structure checked |  |
| Fruit Slicing | [Fruit-Slicing](https://github.com/Ishmael366/Fruit-Slicing) | Unity 5.6.2f1 | `Fruit Ninja Replica/` | Project structure checked |  |
| Level Worlds | [Level-Worlds](https://github.com/Ishmael366/Level-Worlds) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Survival Arena | [Survival-Arena](https://github.com/Ishmael366/Survival-Arena) | Unity 2022.3.62f3 | `.` | Project structure checked |  |
| Endless Runner | [Endless-Runner](https://github.com/Ishmael366/Endless-Runner) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Racing Circuit | [Racing-Circuit](https://github.com/Ishmael366/Racing-Circuit) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Tower Defense | [Tower-Defense-Classic](https://github.com/Ishmael366/Tower-Defense-Classic) | Unity 5.5.0f3 | `Tower Defense Unity Project/` | Project structure checked |  |
| 3D Snake | [3D-Snake](https://github.com/Ishmael366/3D-Snake) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Beat Em Up Fight Game | [Beat-Em-Up-Fight-Game](https://github.com/Ishmael366/Beat-Em-Up-Fight-Game) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Adventure Worlds | [Adventure-Worlds](https://github.com/Ishmael366/Adventure-Worlds) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Snowboard Descent | [Snowboard-Descent](https://github.com/Ishmael366/Snowboard-Descent) | Unity 2018.3.0f2 | `.` | Project structure checked |  |
| Cubethon | [Cubethon](https://github.com/Ishmael366/Cubethon) | Unity 2022.3.62f3 | `.` | Project structure checked |  |
| Terrain Explorer | [Terrain-Explorer](https://github.com/Ishmael366/Terrain-Explorer) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Dark Fantasy Combat | [Dark-Fantasy-Combat](https://github.com/Ishmael366/Dark-Fantasy-Combat) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Jho’s Vengeance | [Jhos-Vengeance](https://github.com/Ishmael366/Jhos-Vengeance) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| First-Person Movement | [First-Person-Movement](https://github.com/Ishmael366/First-Person-Movement) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Web3 Item Shop | [Web3-Item-Shop](https://github.com/Ishmael366/Web3-Item-Shop) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| 3D Chess | [Chess-3D](https://github.com/Ishmael366/Chess-3D) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Adventure Island | [Adventure-Island](https://github.com/Ishmael366/Adventure-Island) | Unity 2017.1.0f3 | `MyFirstGame/` | Project structure checked |  |
| Retro Fortress | [Retro-Fortress](https://github.com/Ishmael366/Retro-Fortress) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Multiplayer Arena | [Multiplayer-Arena](https://github.com/Ishmael366/Multiplayer-Arena) | Unity 5.4.1f1 | `MultiplayerFPS/` | Structure checked; legacy networking | Open MultiplayerFPS for the original Unity project. Multiplayer services and a complete online session have not been verified. |
| Cube Runner | [Cube-Runner](https://github.com/Ishmael366/Cube-Runner) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Driving Circuit | [Driving-Circuit](https://github.com/Ishmael366/Driving-Circuit) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| 3D Adventure | [3D-Adventure](https://github.com/Ishmael366/3D-Adventure) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Level Editor | [Level-Editor](https://github.com/Ishmael366/Level-Editor) | Unity 2022.3.62f1 | `.` | Project structure checked |  |
| Living Ecosystem | [Living-Ecosystem](https://github.com/Ishmael366/Living-Ecosystem) | Unity 2022.3.62f3 | `.` | Project structure checked |  |
| Cube Fall | [Source archive · repository queued](https://raw.githubusercontent.com/Ishmael366/DanPortfolio.github.io/main/unity-cube-fall-original-source.zip) | Unity  | `See repository setup notes` | Upload deferred | Full Unity archive inspected: editor settings and saved scenes present. Dedicated repository transfer queued for tomorrow. |
| Breakout | [Source archive · repository queued](https://raw.githubusercontent.com/Ishmael366/DanPortfolio.github.io/main/unity-breakout-original-source.zip) | Unity  | `See repository setup notes` | Upload deferred | Full Unity archive inspected: editor settings and saved scenes present. Dedicated repository transfer queued for tomorrow. |
| Flappy Bird | [Source archive · repository queued](https://raw.githubusercontent.com/Ishmael366/DanPortfolio.github.io/main/unity-flappy-original-source.zip) | Unity  | `See repository setup notes` | Upload deferred | Full Unity archive inspected: editor settings and saved scenes present. Dedicated repository transfer queued for tomorrow. |
| Doodle Jump | [Source archive · repository queued](https://raw.githubusercontent.com/Ishmael366/DanPortfolio.github.io/main/unity-doodle-original-source.zip) | Unity  | `See repository setup notes` | Upload deferred | Full Unity archive inspected: editor settings and saved scenes present. Dedicated repository transfer queued for tomorrow. |
| Fruit Ninja | [Source archive · repository queued](https://raw.githubusercontent.com/Ishmael366/DanPortfolio.github.io/main/unity-fruit-original-source.zip) | Unity  | `See repository setup notes` | Upload deferred | Full Unity archive inspected: editor settings and saved scenes present. Dedicated repository transfer queued for tomorrow. |
| Terrible Tweeters | [Source archive · repository queued](https://raw.githubusercontent.com/Ishmael366/DanPortfolio.github.io/main/unity-terrible-tweeters-source.zip) | Unity  | `See repository setup notes` | Upload deferred | Full Unity archive inspected: editor settings and saved scenes present. Dedicated repository transfer queued for tomorrow. |
| Neon Rider | [Source archive · repository queued](https://github.com/Ishmael366/Unreal-FPS-Game/releases/download/unity-3d-source-batch/Unity-rider-original-Source.zip) | Unity  | `See repository setup notes` | Upload deferred | Full Unity archive inspected: editor settings and saved scenes present. Dedicated repository transfer queued for tomorrow. |
