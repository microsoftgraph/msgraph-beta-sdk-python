from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .cloud_pc_managed_license_operation import CloudPcManagedLicenseOperation
    from .cloud_pc_managed_license_operation_result import CloudPcManagedLicenseOperationResult
    from .cloud_pc_managed_license_operation_status import CloudPcManagedLicenseOperationStatus

from .cloud_pc_managed_license_operation import CloudPcManagedLicenseOperation

@dataclass
class CloudPcManagedLicenseExtendAccess(CloudPcManagedLicenseOperation, Parsable):
    # The OdataType property
    odata_type: Optional[str] = "#microsoft.graph.cloudPcManagedLicenseExtendAccess"
    # The Microsoft Entra user object identifiers of the users whose access is extended, not their user principal names. A maximum of 1,000 user identifiers can be submitted in one operation. Duplicate values aren't allowed. An invalid identifier or an identifier for a user outside the tenant of the caller produces a failed per-user result rather than failing the entire accepted operation. Required in the submitted operation. Not nullable.
    entra_user_ids: Optional[list[str]] = None
    # The operationStatus property
    operation_status: Optional[CloudPcManagedLicenseOperationStatus] = None
    # The per-user outcomes, with one entry for each identifier supplied in entraUserIds. The collection is empty when operationStatus is inProgress and is populated when the operation reaches a terminal status. Results are returned inline and aren't independently addressable. Read-only. Not nullable.
    results: Optional[list[CloudPcManagedLicenseOperationResult]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CloudPcManagedLicenseExtendAccess:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CloudPcManagedLicenseExtendAccess
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CloudPcManagedLicenseExtendAccess()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .cloud_pc_managed_license_operation import CloudPcManagedLicenseOperation
        from .cloud_pc_managed_license_operation_result import CloudPcManagedLicenseOperationResult
        from .cloud_pc_managed_license_operation_status import CloudPcManagedLicenseOperationStatus

        from .cloud_pc_managed_license_operation import CloudPcManagedLicenseOperation
        from .cloud_pc_managed_license_operation_result import CloudPcManagedLicenseOperationResult
        from .cloud_pc_managed_license_operation_status import CloudPcManagedLicenseOperationStatus

        fields: dict[str, Callable[[Any], None]] = {
            "entraUserIds": lambda n : setattr(self, 'entra_user_ids', n.get_collection_of_primitive_values(str)),
            "operationStatus": lambda n : setattr(self, 'operation_status', n.get_enum_value(CloudPcManagedLicenseOperationStatus)),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(CloudPcManagedLicenseOperationResult)),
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
        writer.write_collection_of_primitive_values("entraUserIds", self.entra_user_ids)
        writer.write_enum_value("operationStatus", self.operation_status)
    

