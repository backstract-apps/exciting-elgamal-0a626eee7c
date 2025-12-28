from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False )
    hashed_password = Column(String, primary_key=False )
    elo_rating = Column(Integer, primary_key=False )
    is_guest = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Games(Base):
    __tablename__ = 'games'
    id = Column(Integer, primary_key=True, autoincrement=True )
    white_player_id = Column(Integer, primary_key=False )
    black_player_id = Column(Integer, primary_key=False )
    result = Column(String, primary_key=False )
    pgn_data = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Puzzles(Base):
    __tablename__ = 'puzzles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    fen_position = Column(String, primary_key=False )
    solution_moves = Column(String, primary_key=False )
    theme = Column(String, primary_key=False )
    difficulty_rating = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class PuzzleAttempts(Base):
    __tablename__ = 'puzzle_attempts'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    puzzle_id = Column(Integer, primary_key=False )
    is_solved = Column(Integer, primary_key=False )
    attempt_moves = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


