from fastapi import APIRouter

router = APIRouter(prefix='/user')

@router.get('/fetch')
def get_user():
    return {'message': 'User fetched successfully'}

