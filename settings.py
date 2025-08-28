# Configuration settings for the Prompt Optimizer project

class Config:
    # NLP model parameters
    NLP_MODEL_NAME = "gpt-3.5-turbo"
    MAX_TOKENS = 150
    TEMPERATURE = 0.7

    # Reinforcement Learning settings
    RL_LEARNING_RATE = 0.01
    RL_DISCOUNT_FACTOR = 0.99
    RL_EXPLORATION_RATE = 1.0
    RL_EXPLORATION_DECAY = 0.995

    # Feedback collection settings
    FEEDBACK_STORAGE_PATH = "data/feedback.json"

    # Performance tracking settings
    PERFORMANCE_LOG_PATH = "logs/performance.log"

    # Logging settings
    LOGGING_LEVEL = "INFO"
    LOGGING_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"

    # Database connection settings (if applicable)
    DATABASE_URI = "sqlite:///data/prompt_optimizer.db"  # Example for SQLite
    DATABASE_TIMEOUT = 5  # seconds

    # Other settings
    SEED = 42  # Random seed for reproducibility
    BATCH_SIZE = 32  # Batch size for processing prompts