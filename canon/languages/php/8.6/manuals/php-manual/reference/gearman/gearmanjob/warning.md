<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanjob/warning.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanJob::warning

Send a warning (deprecated)

# Description

    bool GearmanJob::warning(string $warning)

Sends a warning for this job while it is running.

> [!NOTE]
> This method has been replaced by GearmanJob::sendWarning in the 0.6.0 release of the Gearman extension.

# Parameters

`warning`  
A warning messages.

# Return Values

# See Also

GearmanJob::sendComplete

GearmanJob::sendException

GearmanJob::sendFail
