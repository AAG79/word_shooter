"""
Configuration settings for Word Shooter
"""

import os

class Config:
    """Game configuration class"""
    
    def __init__(self):
        # Screen settings
        self.SCREEN_WIDTH = 1000
        self.SCREEN_HEIGHT = 700
        self.FPS = 60
        
        # Colors
        self.BLACK = (0, 0, 0)
        self.WHITE = (255, 255, 255)
        self.RED = (220, 20, 60)
        self.GREEN = (50, 205, 50)
        self.BLUE = (30, 144, 255)
        self.YELLOW = (255, 215, 0)
        self.PURPLE = (147, 112, 219)
        self.ORANGE = (255, 140, 0)
        self.CYAN = (0, 255, 255)
        self.MAGENTA = (255, 0, 255)
        self.LIGHT_GREEN = (144, 238, 144)
        self.LIGHT_BLUE = (173, 216, 230)
        self.DARK_GRAY = (50, 50, 50)
        
        # Player settings
        self.CROSSHAIR_SIZE = 30
        self.SHOOT_COOLDOWN = 10  # Frames
        
        # Letter settings
        self.LETTER_SIZE = 60
        self.MIN_LETTERS = 15  # Increased for more challenge
        self.MAX_LETTERS = 25  # Increased proportionally
        self.LETTER_SPEED_MIN = 0.5
        self.LETTER_SPEED_MAX = 1.5
        
        # Scoring
        self.POINTS_CORRECT = 100
        self.POINTS_WRONG = -50
        self.TIME_BONUS_MAX = 50
        self.TIME_PENALTY_THRESHOLD = 3600  # Frames (60 seconds = 1 minute)
        self.TIME_PENALTY = -10
        
        # Game settings
        self.LIVES = 3
        self.WORDS_PER_LEVEL = 5
        
        # Audio settings
        self.MUSIC_VOLUME = 0.5
        self.SFX_VOLUME = 0.7
        self.TTS_ENABLED = True
        
        # Word lists by difficulty (expanded for more variety)
        self.WORD_LISTS = {
            'easy': [
                'CAT', 'DOG', 'SUN', 'RUN', 'HAT', 'BAT', 'CUP',
                'PEN', 'BED', 'RED', 'BIG', 'TOP', 'HOP', 'POT',
                'CAR', 'BUS', 'TEA', 'SEA', 'SKY', 'FLY', 'BOX',
                'FOX', 'BAG', 'EGG', 'LEG', 'ARM', 'EYE', 'EAR',
                'TOY', 'BOY', 'DAY', 'WAY', 'KEY', 'BEE', 'ZOO',
                'COW', 'PIG', 'HEN', 'ANT', 'JAR', 'MAP', 'NET',
                'OWL', 'PAW', 'RAT', 'VAN', 'WEB', 'YAK', 'ZIP'
            ],
            'medium': [
                'HOUSE', 'MOUSE', 'BREAD', 'TRAIN', 'PLANE', 'WATER',
                'APPLE', 'HAPPY', 'TIGER', 'HORSE', 'PLANT', 'ROBOT',
                'CHAIR', 'TABLE', 'WINDOW', 'GARDEN', 'FLOWER', 'FAMILY',
                'FRIEND', 'SCHOOL', 'PENCIL', 'BASKET', 'ROCKET', 'DRAGON',
                'CASTLE', 'FOREST', 'ISLAND', 'JUNGLE', 'KITTEN', 'RABBIT',
                'TURTLE', 'MONKEY', 'PARROT', 'SILVER', 'GOLDEN', 'PURPLE',
                'ORANGE', 'YELLOW', 'BUTTON', 'CANDLE', 'FINGER', 'MARKET',
                'PLANET', 'SINGER', 'WINTER', 'SPRING', 'SUMMER', 'AUTUMN'
            ],
            'hard': [
                'ELEPHANT', 'RAINBOW', 'COMPUTER', 'BIRTHDAY', 'ADVENTURE',
                'DINOSAUR', 'BUTTERFLY', 'CHOCOLATE', 'TELESCOPE', 'WONDERFUL',
                'BEAUTIFUL', 'IMPORTANT', 'DIFFERENT', 'FANTASTIC', 'INCREDIBLE',
                'BASKETBALL', 'WATERMELON', 'STRAWBERRY', 'SUBMARINE', 'HURRICANE',
                'ASTRONAUT', 'CROCODILE', 'PINEAPPLE', 'RASPBERRY', 'BLUEBERRY',
                'SUNFLOWER', 'DRAGONFLY', 'SPACESHIP', 'CHAMPAGNE', 'AMBULANCE',
                'TRAMPOLINE', 'VOLLEYBALL', 'SNOWFLAKE', 'PEPPERMINT', 'JELLYFISH',
                'SAXOPHONE', 'XYLOPHONE', 'HARMONICA', 'FLAMINGO', 'KANGAROO'
            ]
        }
        
        # Italian word lists (expanded for more variety)
        self.WORD_LISTS_ITALIAN = {
            'easy': [
                'GATTO', 'CANE', 'SOLE', 'LUNA', 'CASA', 'MARE', 'NEVE',
                'PANE', 'UOVO', 'LATTE', 'MELA', 'PERE', 'FIORE', 'NASO',
                'ORSO', 'LUPO', 'PESCE', 'ROSA', 'VINO', 'SALE', 'RISO',
                'FAME', 'SETE', 'VOCE', 'OCCHI', 'MANO', 'PIEDE', 'TESTA',
                'BOCCA', 'DITO', 'PELO', 'OSSO', 'CIELO', 'TERRA', 'LAGO',
                'MONTE', 'ISOLA', 'BOSCO', 'ERBA', 'VENTO', 'NOTTE', 'GIORNO',
                'PORTA', 'CHIAVE', 'DENTE', 'CUORE', 'MURO', 'TETTO', 'SCALA'
            ],
            'medium': [
                'SCUOLA', 'ALBERO', 'STELLA', 'PIATTO', 'TAVOLO', 'SEDIA',
                'GELATO', 'PIZZA', 'PASTA', 'TRENO', 'AEREO', 'LIBRO',
                'GIOCO', 'AMICO', 'FAMIGLIA', 'BAMBINO', 'RAGAZZO', 'SORELLA',
                'FRATELLO', 'NONNO', 'NONNA', 'MADRE', 'PADRE', 'FINESTRA',
                'GIARDINO', 'STRADA', 'CITTA', 'PAESE', 'CHIESA', 'PIAZZA',
                'MERCATO', 'NEGOZIO', 'SCATOLA', 'BOTTIGLIA', 'BICCHIERE', 'FORCHETTA',
                'COLTELLO', 'CUCCHIAIO', 'VESTITO', 'SCARPA', 'CAPPELLO', 'GUANTO',
                'INVERNO', 'ESTATE', 'PRIMAVERA', 'AUTUNNO', 'MATTINA', 'SERA'
            ],
            'hard': [
                'ELEFANTE', 'ARCOBALENO', 'COMPUTER', 'COMPLEANNO', 'AVVENTURA',
                'DINOSAURO', 'FARFALLA', 'CIOCCOLATO', 'TELESCOPIO', 'MERAVIGLIOSO',
                'BELLISSIMO', 'IMPORTANTE', 'FANTASTICO', 'INCREDIBILE', 'STRABILIANTE',
                'ASTRONAUTA', 'SOTTOMARINO', 'AUTOMOBILE', 'BICICLETTA', 'MOTOCICLETTA',
                'PALLACANESTRO', 'AQUILONE', 'RISTORANTE', 'SUPERMERCATO', 'BIBLIOTECA',
                'INSEGNANTE', 'DOTTORESSA', 'INGEGNERE', 'ARCHITETTO', 'PROGRAMMATORE',
                'CALCOLATRICE', 'FRIGORIFERO', 'ASPIRAPOLVERE', 'LAVASTOVIGLIE', 'PORTAFOGLIO',
                'ACCENDINO', 'CAMPANELLO', 'CAVATAPPI', 'SALVADANAIO', 'PORTACHIAVI'
            ]
        }
        
        # Letter reminder settings
        self.LETTER_REMINDER_INTERVAL = 600  # 10 seconds (600 frames at 60 FPS)
        
        # Paths
        self.BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.ASSETS_DIR = os.path.join(self.BASE_DIR, 'assets')
        
        # Letter colors for variety
        self.LETTER_COLORS = [
            self.RED, self.GREEN, self.BLUE, self.YELLOW,
            self.PURPLE, self.ORANGE, self.CYAN, self.MAGENTA
        ]
