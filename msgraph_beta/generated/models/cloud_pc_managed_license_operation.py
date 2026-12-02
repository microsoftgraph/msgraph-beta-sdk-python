from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .cloud_pc_managed_license_extend_access import CloudPcManagedLicenseExtendAccess

@dataclass
class CloudPcManagedLicenseOperation(AdditionalDataHolder, BackedModel, Parsable):
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The date and time when the service accepts the operation. The value uses ISO 8601 format and is always in UTC. For example, 2026-10-09T09:00:00Z. Read-only. Not nullable.
    created_date_time: Optional[datetime.datetime] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The unique, service-generated identifier for the operation. The service generates this value when it accepts the operation. The value is a GUID with a maximum length of 36 characters and remains stable for the lifetime of the accepted operation. This value isn't an entity key. Use it with retrieveManagedLicenseOperation to retrieve the operation status and results. Read-only. Not nullable.
    operation_request_id: Optional[str] = None
    # The unique identifier of the service plan that selects the target license SKU. The maximum length is 36 characters. Required in the operation submitted to submitManagedLicenseOperation. Not nullable.
    service_plan_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CloudPcManagedLicenseOperation:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CloudPcManagedLicenseOperation
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        try:
            child_node = parse_node.get_child_node("@odata.type")
            mapping_value = child_node.get_str_value() if child_node else None
        except AttributeError:
            mapping_value = None
        if not mapping_value:
            return CloudPcManagedLicenseOperation()
        if mapping_value.casefold() == "#microsoft.graph.cloudPcManagedLicenseExtendAccess".casefold():
            from .cloud_pc_managed_license_extend_access import CloudPcManagedLicenseExtendAccess

            return CloudPcManagedLicenseExtendAccess()
        return CloudPcManagedLicenseOperation()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .cloud_pc_managed_license_extend_access import CloudPcManagedLicenseExtendAccess

        from .cloud_pc_managed_license_extend_access import CloudPcManagedLicenseExtendAccess

        fields: dict[str, Callable[[Any], None]] = {
            "createdDateTime": lambda n : setattr(self, 'created_date_time', n.get_datetime_value()),
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
            "operationRequestId": lambda n : setattr(self, 'operation_request_id', n.get_str_value()),
            "servicePlanId": lambda n : setattr(self, 'service_plan_id', n.get_str_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_str_value("servicePlanId", self.service_plan_id)
        writer.write_additional_data_value(self.additional_data)
    

