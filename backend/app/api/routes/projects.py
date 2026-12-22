
from uuid import UUID

from fastapi import APIRouter, Depends, status,Query

from app.core.security import get_current_user
from app.schemas.project import ProjectCreate, ProjectResponse,ProjectUpdate
from app.services.project_service import ProjectService

router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)

@router.post('/',response_model=ProjectResponse,status_code=status.HTTP_201_CREATED)
async def create_project( project_data: ProjectCreate,current_user=Depends(get_current_user)):
    project = ProjectService.create_project(project_data,UUID(str(current_user.id)))
    return project

@router.get('/',response_model=list[ProjectResponse])
async def get_projects(current_user=Depends(get_current_user)):
    projects = ProjectService.get_projects(UUID(str(current_user.id)))
    return projects

@router.get("/recent", response_model=list[ProjectResponse])
async def get_recent_projects(
    limit: int = Query(default=5, ge=1, le=20),
    current_user=Depends(get_current_user)
):
    return ProjectService.get_recent_projects(
        user_id=UUID(str(current_user.id)),
        limit=limit
    )

@router.get('/{project_id}',response_model=ProjectResponse)
async def get_project_by_id(project_id:UUID,current_user=Depends(get_current_user)):
    project =  ProjectService.get_project_by_id(project_id,UUID(str(current_user.id)))
    return project

@router.patch('/{project_id}',response_model=ProjectResponse)
async def update_project(project_id:UUID,project_data:ProjectUpdate,current_user = Depends(get_current_user)):
    update_data=  ProjectService.update_project(project_id,UUID(str(current_user.id)),project_data)
    return update_data

@router.delete("/{project_id}")
async def delete_project(project_id: UUID,current_user=Depends(get_current_user)):
    ProjectService.delete_project(project_id=project_id,user_id=UUID(str(current_user.id)))

    return {
        "message": "Project deleted successfully"
    }

