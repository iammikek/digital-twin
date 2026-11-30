<!-- Source: PHP Documentation, php/doc-en, reference/com/compersisthelper/initnew.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

COMPersistHelper::InitNew

Initialize object to default state

# Description

    bool COMPersistHelper::InitNew()

Initializes an object to a default state.

# Parameters

# Return Values

# Errors/Exceptions

A `com_exception` is thrown if the associated object does not implement the COM interface IPersistStreamInit, or when calling its IPersistStreamInit::Init method failed.
