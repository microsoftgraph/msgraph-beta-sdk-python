from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class PolicyEvaluationErrorDetail(AdditionalDataHolder, BackedModel, Parsable):
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # The error from evaluating policy applicability, or null when no applicability error occurred.
    applicability_evaluation_error: Optional[str] = None
    # The error from evaluating the policy effect, or null when no effect evaluation error occurred.
    effect_evaluation_error: Optional[str] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The error from loading the policy, or null when no loading error occurred.
    policy_loading_error: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PolicyEvaluationErrorDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PolicyEvaluationErrorDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PolicyEvaluationErrorDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "applicabilityEvaluationError": lambda n : setattr(self, 'applicability_evaluation_error', n.get_str_value()),
            "effectEvaluationError": lambda n : setattr(self, 'effect_evaluation_error', n.get_str_value()),
            "@odata.type": lambda n : setattr(self, 'odata_type', n.get_str_value()),
            "policyLoadingError": lambda n : setattr(self, 'policy_loading_error', n.get_str_value()),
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
        writer.write_str_value("applicabilityEvaluationError", self.applicability_evaluation_error)
        writer.write_str_value("effectEvaluationError", self.effect_evaluation_error)
        writer.write_str_value("@odata.type", self.odata_type)
        writer.write_str_value("policyLoadingError", self.policy_loading_error)
        writer.write_additional_data_value(self.additional_data)
    

