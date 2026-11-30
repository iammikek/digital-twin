<!-- Source: PHP Documentation, php/doc-en, reference/com/compersisthelper/getcurfilename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

COMPersistHelper::GetCurFileName

Get current filename

# Description

    string COMPersistHelper::GetCurFileName()

Retrieves the current name of the file associated with the object.

# Parameters

# Return Values

Returns the current name of the file associated with the object.

# Errors/Exceptions

A `com_exception` is thrown if the associated object does not implement the COM interface IPersistFile, or when calling the IPersistFile::GetCurFile method failed.
