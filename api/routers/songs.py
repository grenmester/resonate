from uuid import UUID

from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from database import SessionDep
from models import Song
from schemas import (
    CreateSongRequest,
    GetSongResponse,
    ListSongsResponse,
    Response,
    UpdateSongRequest,
)

router = APIRouter(prefix="/songs", tags=["songs"])


@router.post("/", response_model=Response)
async def create_song(req: CreateSongRequest, session: SessionDep) -> Response:
    song = Song(**req.model_dump())
    session.add(song)

    try:
        await session.commit()
        return Response.model_validate(song)
    except Exception as e:
        await session.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/")
async def list_songs(db: SessionDep) -> ListSongsResponse:
    result = await db.execute(select(Song))
    songs = result.scalars().all()
    return ListSongsResponse(songs=[GetSongResponse.model_validate(song) for song in songs])


@router.get("/{song_id}", response_model=GetSongResponse)
async def get_song(song_id: UUID, session: SessionDep) -> GetSongResponse:
    result = await session.execute(select(Song).where(Song.id == song_id))
    song = result.scalars().first()

    if song is None:
        raise HTTPException(status_code=404, detail="Song not found")

    return GetSongResponse.model_validate(song)


@router.put("/{song_id}", response_model=Response)
async def update_song(song_id: UUID, req: UpdateSongRequest, session: SessionDep) -> Response:
    result = await session.execute(select(Song).where(Song.id == song_id))
    song = result.scalars().first()

    if song is None:
        raise HTTPException(status_code=404, detail="Song not found")

    song_data = req.model_dump(exclude_unset=True)
    for key, value in song_data.items():
        setattr(song, key, value)

    try:
        await session.commit()
        return Response.model_validate(song)
    except Exception as e:
        await session.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{song_id}", response_model=Response)
async def delete_song(song_id: UUID, session: SessionDep) -> Response:
    result = await session.execute(select(Song).where(Song.id == song_id))
    song = result.scalars().first()

    if song is None:
        raise HTTPException(status_code=404, detail="Song not found")

    await session.delete(song)

    try:
        await session.commit()
        return Response.model_validate(song)
    except Exception as e:
        await session.rollback()
        raise HTTPException(status_code=400, detail=str(e))
