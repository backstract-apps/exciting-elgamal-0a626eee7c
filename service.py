from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_games(db: Session, raw_data: schemas.PostGames):
    white_player_id: int = raw_data.white_player_id
    black_player_id: int = raw_data.black_player_id
    result: str = raw_data.result
    pgn_data: str = raw_data.pgn_data
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "result": result,
        "pgn_data": pgn_data,
        "created_at_dt": created_at_dt,
        "black_player_id": black_player_id,
        "white_player_id": white_player_id,
    }
    new_games = models.Games(**record_to_be_added)
    db.add(new_games)
    db.commit()
    # db.refresh(new_games)
    games_inserted_record = new_games.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_inserted_record": games_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_puzzles(db: Session):

    query = db.query(models.Puzzles)

    puzzles_all = query.all()
    puzzles_all = (
        [new_data.to_dict() for new_data in puzzles_all] if puzzles_all else puzzles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"puzzles_all": puzzles_all},
    }
    return res


async def put_puzzle_attempts_id(db: Session, raw_data: schemas.PutPuzzleAttemptsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    puzzle_id: int = raw_data.puzzle_id
    is_solved: int = raw_data.is_solved
    attempt_moves: str = raw_data.attempt_moves
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PuzzleAttempts)
    query = query.filter(and_(models.PuzzleAttempts.id == id))
    puzzle_attempts_edited_record = query.first()

    if puzzle_attempts_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_solved": is_solved,
            "puzzle_id": puzzle_id,
            "attempt_moves": attempt_moves,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(puzzle_attempts_edited_record, key, value)

        db.commit()

        # db.refresh(puzzle_attempts_edited_record)

        puzzle_attempts_edited_record = (
            puzzle_attempts_edited_record.to_dict()
            if hasattr(puzzle_attempts_edited_record, "to_dict")
            else vars(puzzle_attempts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"puzzle_attempts_edited_record": puzzle_attempts_edited_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_puzzle_attempts_id(db: Session, id: int):

    query = db.query(models.PuzzleAttempts)
    query = query.filter(and_(models.PuzzleAttempts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        puzzle_attempts_deleted = record_to_delete.to_dict()
    else:
        puzzle_attempts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"puzzle_attempts_deleted": puzzle_attempts_deleted},
    }
    return res


async def get_games(db: Session):

    query = db.query(models.Games)

    games_all = query.all()
    games_all = (
        [new_data.to_dict() for new_data in games_all] if games_all else games_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_all": games_all},
    }
    return res


async def get_puzzle_attempts(db: Session):

    query = db.query(models.PuzzleAttempts)

    puzzle_attempts_all = query.all()
    puzzle_attempts_all = (
        [new_data.to_dict() for new_data in puzzle_attempts_all]
        if puzzle_attempts_all
        else puzzle_attempts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"puzzle_attempts_all": puzzle_attempts_all},
    }
    return res


async def get_puzzles_id(db: Session, id: int):

    query = db.query(models.Puzzles)
    query = query.filter(and_(models.Puzzles.id == id))

    puzzles_one = query.first()

    puzzles_one = (
        (
            puzzles_one.to_dict()
            if hasattr(puzzles_one, "to_dict")
            else vars(puzzles_one)
        )
        if puzzles_one
        else puzzles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"puzzles_one": puzzles_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_puzzle_attempts(db: Session, raw_data: schemas.PostPuzzleAttempts):
    user_id: int = raw_data.user_id
    puzzle_id: int = raw_data.puzzle_id
    is_solved: int = raw_data.is_solved
    attempt_moves: str = raw_data.attempt_moves
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "is_solved": is_solved,
        "puzzle_id": puzzle_id,
        "attempt_moves": attempt_moves,
        "created_at_dt": created_at_dt,
    }
    new_puzzle_attempts = models.PuzzleAttempts(**record_to_be_added)
    db.add(new_puzzle_attempts)
    db.commit()
    # db.refresh(new_puzzle_attempts)
    puzzle_attempts_inserted_record = new_puzzle_attempts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"puzzle_attempts_inserted_record": puzzle_attempts_inserted_record},
    }
    return res


async def get_games_id(db: Session, id: int):

    query = db.query(models.Games)
    query = query.filter(and_(models.Games.id == id))

    games_one = query.first()

    games_one = (
        (games_one.to_dict() if hasattr(games_one, "to_dict") else vars(games_one))
        if games_one
        else games_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_one": games_one},
    }
    return res


async def get_puzzle_attempts_id(db: Session, id: int):

    query = db.query(models.PuzzleAttempts)
    query = query.filter(and_(models.PuzzleAttempts.id == id))

    puzzle_attempts_one = query.first()

    puzzle_attempts_one = (
        (
            puzzle_attempts_one.to_dict()
            if hasattr(puzzle_attempts_one, "to_dict")
            else vars(puzzle_attempts_one)
        )
        if puzzle_attempts_one
        else puzzle_attempts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"puzzle_attempts_one": puzzle_attempts_one},
    }
    return res


async def post_puzzles(db: Session, raw_data: schemas.PostPuzzles):
    fen_position: str = raw_data.fen_position
    solution_moves: str = raw_data.solution_moves
    theme: str = raw_data.theme
    difficulty_rating: int = raw_data.difficulty_rating
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "theme": theme,
        "fen_position": fen_position,
        "created_at_dt": created_at_dt,
        "solution_moves": solution_moves,
        "difficulty_rating": difficulty_rating,
    }
    new_puzzles = models.Puzzles(**record_to_be_added)
    db.add(new_puzzles)
    db.commit()
    # db.refresh(new_puzzles)
    puzzles_inserted_record = new_puzzles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"puzzles_inserted_record": puzzles_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    hashed_password: str = raw_data.hashed_password
    elo_rating: int = raw_data.elo_rating
    is_guest: int = raw_data.is_guest
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "is_guest": is_guest,
        "username": username,
        "elo_rating": elo_rating,
        "created_at_dt": created_at_dt,
        "hashed_password": hashed_password,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_games_id(db: Session, raw_data: schemas.PutGamesId):
    id: int = raw_data.id
    white_player_id: int = raw_data.white_player_id
    black_player_id: int = raw_data.black_player_id
    result: str = raw_data.result
    pgn_data: str = raw_data.pgn_data
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Games)
    query = query.filter(and_(models.Games.id == id))
    games_edited_record = query.first()

    if games_edited_record:
        for key, value in {
            "id": id,
            "result": result,
            "pgn_data": pgn_data,
            "created_at_dt": created_at_dt,
            "black_player_id": black_player_id,
            "white_player_id": white_player_id,
        }.items():
            setattr(games_edited_record, key, value)

        db.commit()

        # db.refresh(games_edited_record)

        games_edited_record = (
            games_edited_record.to_dict()
            if hasattr(games_edited_record, "to_dict")
            else vars(games_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_edited_record": games_edited_record},
    }
    return res


async def delete_puzzles_id(db: Session, id: int):

    query = db.query(models.Puzzles)
    query = query.filter(and_(models.Puzzles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        puzzles_deleted = record_to_delete.to_dict()
    else:
        puzzles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"puzzles_deleted": puzzles_deleted},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    hashed_password: str = raw_data.hashed_password
    elo_rating: int = raw_data.elo_rating
    is_guest: int = raw_data.is_guest
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "is_guest": is_guest,
            "username": username,
            "elo_rating": elo_rating,
            "created_at_dt": created_at_dt,
            "hashed_password": hashed_password,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_puzzles_id(db: Session, raw_data: schemas.PutPuzzlesId):
    id: int = raw_data.id
    fen_position: str = raw_data.fen_position
    solution_moves: str = raw_data.solution_moves
    theme: str = raw_data.theme
    difficulty_rating: int = raw_data.difficulty_rating
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Puzzles)
    query = query.filter(and_(models.Puzzles.id == id))
    puzzles_edited_record = query.first()

    if puzzles_edited_record:
        for key, value in {
            "id": id,
            "theme": theme,
            "fen_position": fen_position,
            "created_at_dt": created_at_dt,
            "solution_moves": solution_moves,
            "difficulty_rating": difficulty_rating,
        }.items():
            setattr(puzzles_edited_record, key, value)

        db.commit()

        # db.refresh(puzzles_edited_record)

        puzzles_edited_record = (
            puzzles_edited_record.to_dict()
            if hasattr(puzzles_edited_record, "to_dict")
            else vars(puzzles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"puzzles_edited_record": puzzles_edited_record},
    }
    return res


async def delete_games_id(db: Session, id: int):

    query = db.query(models.Games)
    query = query.filter(and_(models.Games.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        games_deleted = record_to_delete.to_dict()
    else:
        games_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"games_deleted": games_deleted},
    }
    return res
