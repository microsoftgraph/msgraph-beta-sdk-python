from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .cloud_pc_managed_license_operation_failure_code import CloudPcManagedLicenseOperationFailureCode
    from .cloud_pc_managed_license_operation_status import CloudPcManagedLicenseOperationStatus

@dataclass
class CloudPcManagedLicenseOperationResult(AdditionalDataHolder, BackedModel, Parsable):
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The Microsoft Entra user object identifier to which the result applies that matches one of the values supplied in entraUserIds when the operation was submitted. This value isn't a user principal name or an entity key. Results are returned inline as part of the operation and can't be retrieved individually. Read-only. Not nullable.
    entra_user_id: Optional[str] = None
    # The reason the operation failed for this user. Returned only when operationResultStatus is failed. The possible values are: internalServiceError, noActiveProvisioningPolicyAssignment, userLicenseAssignmentNotEnabled, maximumAccessDurationExceeded, sufficientAccessTimeRemaining, noEligibleLicenseAvailable, unknownFutureValue. Read-only. Nullable.
    failure_code: Optional[CloudPcManagedLicenseOperationFailureCode] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The operationResultStatus property
    operation_result_status: Optional[CloudPcManagedLicenseOperationStatus] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CloudPcManagedLicenseOperationResult:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CloudPcManagedLicenseOperationResult
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CloudPcManagedLicenseOperationResult()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .cloud_pc_managed_license_operation_failure_code import CloudPcManagedLicenseOperationFailureCode
        from .cloud_pc_managed_license_operation_status import CloudPcManagedLicenseOperationStatus

        from .cloud_pc_managed_license_operation_failure_code import CloudPcManagedLicenseOperationFailureCode
        from .cloud_pc_managed_license_operation_status import CloudPcManagedLicenseOperationStatus

        fields: dict[str, Callable[[Any], None]] = {
            "entraUserId": lambda n : setattr(self, 'entra_user_id', n.get_str_value()),
            "failureCode": lambda n : setattr(self, 'failure_code', n.get_enum_value(CloudPcManagedLicenseOperationFailureCode)),
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
            "operationResultStatus": lambda n : setattr(self, 'operation_result_status', n.get_enum_value(CloudPcManagedLicenseOperationStatus)),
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
        writer.write_enum_value("operationResultStatus", self.operation_result_status)
        writer.write_additional_data_value(self.additional_data)
    

