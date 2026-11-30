<!-- Source: PHP Documentation, php/doc-en, reference/com/compersisthelper/savetostream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

COMPersistHelper::SaveToStream

Save object to stream

# Description

    bool COMPersistHelper::SaveToStream(resource $stream)

Saves an object to the specified stream.

# Parameters

`stream`  
The stream `resource` to which to save the object.

# Return Values

# Errors/Exceptions

A `com_exception` is thrown if the associated object does neither implement the COM interface IPersistStream nor IPersistStreamInit, or when calling the IPersistStream::Save method failed.
