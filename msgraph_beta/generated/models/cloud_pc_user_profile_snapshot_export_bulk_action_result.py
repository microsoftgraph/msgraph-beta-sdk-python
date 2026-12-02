from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .cloud_pc_user_profile_bulk_action_result import CloudPcUserProfileBulkActionResult

from .cloud_pc_user_profile_bulk_action_result import CloudPcUserProfileBulkActionResult

@dataclass
class CloudPcUserProfileSnapshotExportBulkActionResult(CloudPcUserProfileBulkActionResult, Parsable):
    # The OdataType property
    odata_type: Optional[str] = "#microsoft.graph.cloudPcUserProfileSnapshotExportBulkActionResult"
    # Indicates the snapshot IDs that were rejected by the backend service due to input validation and didn't launch. The collection is always present but is empty when no snapshot IDs failed. Read-Only.
    failed_snapshot_ids: Optional[list[str]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CloudPcUserProfileSnapshotExportBulkActionResult:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CloudPcUserProfileSnapshotExportBulkActionResult
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CloudPcUserProfileSnapshotExportBulkActionResult()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .cloud_pc_user_profile_bulk_action_result import CloudPcUserProfileBulkActionResult

        from .cloud_pc_user_profile_bulk_action_result import CloudPcUserProfileBulkActionResult

        fields: dict[str, Callable[[Any], None]] = {
            "failedSnapshotIds": lambda n : setattr(self, 'failed_snapshot_ids', n.get_collection_of_primitive_values(str)),
        }
        super_fields = super().get_field_deserializers()
        fields.update(super_fields)
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        super().serialize(writer)
        writer.write_collection_of_primitive_values("failedSnapshotIds", self.failed_snapshot_ids)
    

