<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/setdata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::setData

Set application data (deprecated)

# Description

    bool GearmanClient::setData(string $data)

Sets some arbitrary application data that can later be retrieved by GearmanClient::data.

> [!NOTE]
> This method has been replaced by GearmanClient::setContext in the 0.6.0 release of the Gearman extension.

# Parameters

`data`  

# Return Values

Always returns `true`.

# See Also

GearmanClient::data
