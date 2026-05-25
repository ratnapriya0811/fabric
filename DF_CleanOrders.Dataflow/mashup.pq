[DefaultOutputDestinationSettings = [DestinationDefinition = [Kind = "Reference", QueryName = "DefaultDestination", IsNewTarget = true], UpdateMethod = [Kind = "Replace"], DestinationTypeSettings = [Kind = "Table"]], StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "orders_bronze_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared orders_bronze = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "a73442ad-f17f-413d-bf13-254c9ba25f4c"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "61648b0b-79eb-4199-8101-ee082c220bff"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "orders_bronze", ItemKind = "Table"]}[Data],
  #"Filtered rows" = Table.SelectRows(#"Navigation 2", each ([order_amount] <> null)),
  #"Added custom" = Table.AddColumn(#"Filtered rows", "revenue_band", each if [order_amount] > 1000 then "High" else "Low")
in
  #"Added custom";
shared NavigationQuery = let
  Source = Lakehouse.Contents([CreateNavigationProperties = false, EnableFolding = false, HierarchicalNavigation = true]),
  Navigation = Source{[workspaceId = "a73442ad-f17f-413d-bf13-254c9ba25f4c"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "61648b0b-79eb-4199-8101-ee082c220bff"]}[Data]
in
  #"Navigation 1";
shared DefaultDestination = Lakehouse.Contents([EnableFolding = false]){[workspaceId = "a73442ad-f17f-413d-bf13-254c9ba25f4c"]}[Data]{[lakehouseId = "2e146c5d-8772-450d-ae17-e1a666c9d947"]}[Data];
shared orders_bronze_DataDestination = let
  Pattern = Lakehouse.Contents([CreateNavigationProperties = false, EnableFolding = false, HierarchicalNavigation = true]),
  Navigation_1 = Pattern{[workspaceId = "a73442ad-f17f-413d-bf13-254c9ba25f4c"]}[Data],
  Navigation_2 = Navigation_1{[lakehouseId = "61648b0b-79eb-4199-8101-ee082c220bff"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "orders_silver", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
