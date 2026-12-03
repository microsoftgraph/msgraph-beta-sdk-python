from enum import Enum

class CloudPcManagedLicenseOperationFailureCode(str, Enum):
    InternalServiceError = "internalServiceError",
    NoActiveProvisioningPolicyAssignment = "noActiveProvisioningPolicyAssignment",
    UserLicenseAssignmentNotEnabled = "userLicenseAssignmentNotEnabled",
    MaximumAccessDurationExceeded = "maximumAccessDurationExceeded",
    SufficientAccessTimeRemaining = "sufficientAccessTimeRemaining",
    NoEligibleLicenseAvailable = "noEligibleLicenseAvailable",
    UnknownFutureValue = "unknownFutureValue",

