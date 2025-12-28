from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    elo_rating: Optional[int]=None
    is_guest: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    elo_rating: Optional[int]=None
    is_guest: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Games(BaseModel):
    white_player_id: Optional[int]=None
    black_player_id: Optional[int]=None
    result: Optional[str]=None
    pgn_data: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGames(BaseModel):
    white_player_id: Optional[int]=None
    black_player_id: Optional[int]=None
    result: Optional[str]=None
    pgn_data: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Puzzles(BaseModel):
    fen_position: Optional[str]=None
    solution_moves: Optional[str]=None
    theme: Optional[str]=None
    difficulty_rating: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadPuzzles(BaseModel):
    fen_position: Optional[str]=None
    solution_moves: Optional[str]=None
    theme: Optional[str]=None
    difficulty_rating: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PuzzleAttempts(BaseModel):
    user_id: Optional[int]=None
    puzzle_id: Optional[int]=None
    is_solved: Optional[int]=None
    attempt_moves: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPuzzleAttempts(BaseModel):
    user_id: Optional[int]=None
    puzzle_id: Optional[int]=None
    is_solved: Optional[int]=None
    attempt_moves: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostGames(BaseModel):
    white_player_id: Optional[int]=None
    black_player_id: Optional[int]=None
    result: Optional[str]=None
    pgn_data: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPuzzleAttemptsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    puzzle_id: Optional[int]=None
    is_solved: Optional[int]=None
    attempt_moves: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPuzzleAttempts(BaseModel):
    user_id: Optional[int]=None
    puzzle_id: Optional[int]=None
    is_solved: Optional[int]=None
    attempt_moves: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPuzzles(BaseModel):
    fen_position: Optional[str]=None
    solution_moves: Optional[str]=None
    theme: Optional[str]=None
    difficulty_rating: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    elo_rating: Optional[int]=None
    is_guest: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGamesId(BaseModel):
    id: int = Field(...)
    white_player_id: Optional[int]=None
    black_player_id: Optional[int]=None
    result: Optional[str]=None
    pgn_data: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    elo_rating: Optional[int]=None
    is_guest: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPuzzlesId(BaseModel):
    id: int = Field(...)
    fen_position: Optional[str]=None
    solution_moves: Optional[str]=None
    theme: Optional[str]=None
    difficulty_rating: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePuzzleAttemptsIdQueryParams(BaseModel):
    """Query parameter validation for delete_puzzle_attempts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPuzzlesIdQueryParams(BaseModel):
    """Query parameter validation for get_puzzles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGamesIdQueryParams(BaseModel):
    """Query parameter validation for get_games_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPuzzleAttemptsIdQueryParams(BaseModel):
    """Query parameter validation for get_puzzle_attempts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePuzzlesIdQueryParams(BaseModel):
    """Query parameter validation for delete_puzzles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGamesIdQueryParams(BaseModel):
    """Query parameter validation for delete_games_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
