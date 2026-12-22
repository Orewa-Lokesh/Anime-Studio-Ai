from uuid import UUID

from fastapi import HTTPException, status

from app.services.supabase_service import supabase
from app.schemas.project import ProjectCreate,ProjectUpdate
import logging

logger = logging.getLogger(__name__)
class ProjectService:
    @staticmethod
    def create_project( project_data: ProjectCreate,user_id: UUID):
        project = project_data.model_dump()
        project["user_id"] = str(user_id)
        try:
            response = supabase.table('projects').insert(project).execute()
            if not response.data:
                 raise HTTPException(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail="Failed to create project"
                )
            return response.data[0]
        except HTTPException:
            raise
        except Exception:
            logger.exception("Project creation failed")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Something went wrong while creating project"
            )
    @staticmethod
    def get_projects(user_id: UUID):
        try:
            response = (
                supabase
                .table("projects")
                .select("*")
                .eq("user_id", str(user_id))
                .order("created_at", desc=True)
                .execute()
            )

            return response.data

        except Exception:
            logger.exception("Failed to fetch projects")

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to retrieve projects"
            )

    @staticmethod
    def get_project_by_id(project_id: UUID, user_id: UUID):
        try:
            response = (
                supabase
                .table("projects")
                .select("*")
                .eq("id", str(project_id))
                .eq("user_id", str(user_id))
                .execute()
            )

            if not response.data:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Project not found"
                )

            return response.data[0]

        except HTTPException:
            raise

        except Exception:
            logger.exception("Failed to retrieve project")

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to retrieve project"
            )
    @staticmethod
    def update_project(project_id: UUID,  user_id: UUID,project_data:ProjectUpdate):
        try:
            update_data = project_data.model_dump(exclude_unset=True);
            if not update_data:
             raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fields provided for update"
             )
            response = (
            supabase.table('projects').update(update_data).eq('id',str(project_id)).eq("user_id", str(user_id)).execute()
            )

            if not response.data:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Project not found"
            )
            return response.data[0]
        except HTTPException:
            raise
        except Exception:
            logger.exception("Project update failed")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to update project"
            )
    @staticmethod
    def delete_project(project_id: UUID, user_id: UUID):
        try:
            response = (
            supabase.table("projects")
            .delete()
            .eq("id", str(project_id))
            .eq("user_id", str(user_id))
            .select("id")
            .execute()
        )

            if not response.data:
             raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )

            return True

        except HTTPException:
            raise

        except Exception:
            logger.exception("Project deletion failed")
            raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete project"
            )
    
    @staticmethod
    def get_recent_projects(user_id: UUID, limit: int = 5):
        try:
            response = (
            supabase.table("projects")
            .select("*")
            .eq("user_id", str(user_id))
            .order("updated_at", desc=True)
            .limit(limit)
            .execute()
        )

            return response.data

        except Exception:
            logger.exception("Failed to retrieve recent projects")
            raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve recent projects"
        )