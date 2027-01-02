UEHelpers       = require("UEHelpers")
local JSON      = require("json")

RegisterKeyBind(Key.ONE, { ModifierKey.CONTROL }, function()
    print("[AParadiseKiller] activated")

    if not active then
        active = true
    end
end)

RegisterKeyBind(Key.TWO, { ModifierKey.CONTROL }, function()
    local player = FindFirstOf("YMKCharacter")
    local component = player.PlayerRespawnComponent:Get()
    component:SetPropertyValue("StartRespawnIfLowerThan", 999999.0)
    print("[Respawn] StartRespawnIfLowerThan updated")
    ExecuteWithDelay(50, function()
        component:SetPropertyValue("StartRespawnIfLowerThan", -550.0)
        print("[Respawn] Restored default threshold")
    end)
end)

RegisterKeyBind(Key.THREE, { ModifierKey.CONTROL }, function()
    InventoryItemDataByName = {}

    function BuildInventoryItemDataLookup(ItemDataType)
        local objects = FindAllOf("InventoryItemData")
        objects = TableConcat(objects, FindAllOf("VendingMachineItemData"))
        objects = TableConcat(objects, FindAllOf("MusicTrackItemData"))
        objects = TableConcat(objects, FindAllOf("LocationItemData"))

        local count = 0

        for _, obj in pairs(objects) do
            local ok, internalName, itemName, itemDescription = pcall(function()
                local className = obj:GetClass():GetFName():ToString()

                --if className ~= ItemDataType then
                --    return nil
                --end

                local name = obj:GetFName():ToString()

                local nameStruct = obj:GetPropertyValue("ItemName"):ToString()
                local descriptionStruct = obj:GetPropertyValue("ItemDescription"):ToString()
                
                return name, nameStruct, descriptionStruct
            end)
            if ok and internalName then
                print("Internal name: " .. tostring(internalName))
                print("Item name: " .. tostring(itemName))
                print("Description: " .. tostring(itemDescription))

                InventoryItemDataByName[internalName] = {
                    name = itemName,
                    description = itemDescription
                }
                count = count + 1
            end
        end

        print("Found " .. tostring(count) .. " inventory items.")
        print(JSON:encode(InventoryItemDataByName))
    end

    function GetInventoryItemData(itemName)
        return InventoryItemDataByName[itemName]
    end

    BuildInventoryItemDataLookup("VendingMachineItemData")
end)

RegisterKeyBind(Key.FOUR, { ModifierKey.CONTROL }, function()
    local item = StaticFindObject("/Game/Assets/Inventory/ItemData/Collectables/Drinks/Collectable_Drink_Acid2.Collectable_Drink_Acid2")

    if item then
        print(1)
        item:SetPropertyValue("MaximumNumberThatCanBeOwned", 3)
        item:SetPropertyValue("VendingMachinePosition", FName("A2"))
    end

    local item = StaticFindObject("/Game/Assets/Collections/ItemData/Drinks/DrinkItems/Drink_Acid.Drink_Acid")

    if item then
        print(2)
        item:SetPropertyValue("MaximumNumberThatCanBeOwned", 3)
    end

    local machine = FindFirstOf("VendingMachine_Blueprint_C")

    local function InspectObject(label, object)
        if not object then
            print(label, "NOT FOUND")
            return
        end

        print("==========", label, "==========")
        print("Object:", object:GetFullName())
        print("Class:", object:GetClass():GetFullName())

        object:GetClass():ForEachProperty(function(property)
            local name = property:GetFName():ToString()
            local propertyType = property:GetClass():GetFName():ToString()

            print(name, "|", propertyType)
        end)
    end

    if machine then
        InspectObject("STORE", machine:GetPropertyValue("Store"))
        InspectObject("INVENTORY", machine:GetPropertyValue("Inventory"))
    end
end)

RegisterKeyBind(Key.FIVE, { ModifierKey.CONTROL }, function()
    local condition = StaticFindObject(
        "/Game/Dialogue/Scripts/VendingMachines/Vending_Machine_Generic.Vending_Machine_Generic:DialogueCondition_CollectionItem_0"
    )

    if condition then
        local class = condition:GetClass():GetSuperStruct()
        local parent = class:GetSuperStruct()

        print("Grandparent:", parent:GetFName():ToString())

        parent:ForEachFunction(function(fn)
            print("Function:", fn:GetFName():ToString())
        end)

        parent:ForEachProperty(function(prop)
            print(
                "Property:",
                prop:GetFName():ToString(),
                prop:GetClass():GetFName():ToString()
            )
        end)
    end
end)


RegisterKeyBind(Key.EIGHT, { ModifierKey.CONTROL }, function()
    local item = StaticFindObject(
    "/Game/Assets/Inventory/ItemData/Collectables/Collectable_RottenEgg.Collectable_RottenEgg")

    item.ItemName = FText("Archipelago Item")
    print(item.ItemName:ToString())

    item.ItemDescription = FText("This is a test for an Archipelago item!")
    print(item.ItemDescription:ToString())

    local player = FindFirstOf("YMKCharacter")
end)

RegisterKeyBind(Key.NINE, { ModifierKey.CONTROL }, function()
    print('jippie')
    local player = FindFirstOf("YMKCharacter")

    local inventory = player.InventoryComponent:Get()
    local itemData = StaticFindObject("/Game/Assets/Inventory/ItemData/Phone/Starlight.Starlight")
    print(itemData:GetPropertyValue("MaximumNumberThatCanBeOwned"))
    itemData:SetPropertyValue("MaximumNumberThatCanBeOwned", 5)
    print(itemData:GetPropertyValue("MaximumNumberThatCanBeOwned"))

    -- inventory:RemoveItem(FName("Collectable_PyramidCharm"), 1)
    -- inventory:GiveItem(FName("Collectable_PyramidCharm"), 1)
    
    inventory:GiveItem(FName("GoldCoin_117"), 1)
    --[[
    inventory:GiveItem(FName("SymbolSDCard_SKY"), 1)
    inventory:GiveItem(FName("SymbolSDCard_Pyramids"), 1)
    inventory:GiveItem(FName("SymbolSDCard_Worship_FromVending"), 1)
    ]]
    local knowledge = player.KnowledgeComponent:Get()
    local infoData = StaticFindObject("/Game/Assets/CaseFiles/SealFirst/SuppotingData/Lydia_Knife.Lydia_Knife")
    --print('infomax' .. infoData:GetPropertyValue("MaximumNumberThatCanBeOwned"))
    --infoData:SetPropertyValue("MaximumNumberThatCanBeOwned", 2)
    --print('infomax' .. infoData:GetPropertyValue("MaximumNumberThatCanBeOwned"))

    knowledge:GainKnowledge(FName("NewGhost_ZealousCarving"))
    knowledge:GainKnowledge(FName("UnlockedFastTravel"))
    knowledge:GainKnowledge(FName("DoubleJumpKnowledge"))
    knowledge:GainKnowledge(FName("DashKnowledge"))
    knowledge:GainKnowledge(FName("MeditationKnowledge"))
    
end)

RegisterKeyBind(Key.SIX, { ModifierKey.CONTROL }, function()
    RegisterHook(
        "/Script/ParadiseKiller.ItemMonitorComponent:OnInventoryItemGained",
        function(Context, affectedActor, itemId)
            ConsoleLog(
                "[AP] Awarded item ID: " ..
                tostring(itemId:get():ToString())
            )
        end
    )
    RegisterHook(
        "/Script/ParadiseKiller.InventoryComponent:CanPickUpItem",
        function(Context, ItemData)
            ConsoleLog("[AP] CanPickUpItem PRE")
        end,
        function(Context, ItemData)
            ConsoleLog("[AP] CanPickUpItem POST")
        end
    )
    -- Diagnostic: inspect the item-data object passed to CanPickUpItem.
    local hookId = RegisterHook(
        "/Script/ParadiseKiller.InventoryComponent:CanPickUpItem",
        function(Context, ItemData)
            local itemData = ItemData:get()

            if not itemData or not itemData:IsValid() then
                ConsoleLog("[AP] CanPickUpItem: invalid ItemData")
                return
            end

            ConsoleLog("=== CanPickUpItem ===")
            ConsoleLog("ItemData: " .. itemData:GetFullName())

            local ok, itemName = pcall(function()
                return itemData:GetItemName()
            end)

            if ok and itemName then
                ConsoleLog("GetItemName: " .. tostring(itemName))
            else
                ConsoleLog("GetItemName unavailable")
            end

            local okCategory, category = pcall(function()
                return itemData:GetItemCategory()
            end)

            if okCategory and category then
                ConsoleLog("Category: " .. tostring(category))
            end

            local okClass, itemClass = pcall(function()
                return itemData:GetPropertyValue("InventoryItem")
            end)

            if okClass and itemClass then
                ConsoleLog("InventoryItem property: " .. tostring(itemClass))
            end
        end
    )

    ConsoleLog("[AP] CanPickUpItem diagnostic hook registered: " .. tostring(hookId))

    preID, postID = RegisterHook(
        "Function /Script/ParadiseKiller.ItemMonitorComponent:OnInventoryItemGained",
        function(Context, affectedActor, itemId)
            local actor = affectedActor:get()

            ConsoleLog("=== Inventory item gained ===")
            ConsoleLog("Item ID: " .. itemId:get():ToString())

            if actor ~= nil then
                ConsoleLog("Affected actor: " .. actor:GetFullName())
                ConsoleLog("Affected class: " .. actor:GetClass():GetFullName())
            else
                ConsoleLog("Affected actor: nil")
            end
        end
    )
    
    RegisterHook(
        "/Game/Assets/Blueprints/Blueprints_Pickups/Blueprint_Pickup_Parent.Blueprint_Pickup_Parent_C:OnRemovedItemFromWorld",
        function(Context)
            local actor = Context:get()

            ConsoleLog("=== Pickup removed from world ===")
            ConsoleLog("Actor: " .. actor:GetFullName())
            ConsoleLog("Class: " .. actor:GetClass():GetFullName())

            local itemData = actor:GetPropertyValue("InventoryItemData")
            if itemData ~= nil then
                ConsoleLog("Item data: " .. itemData:GetFullName())
            end
        end
    )

    local spawnPreID, spawnPostID = RegisterHook(
        "Function /Game/Assets/Blueprints/Blueprints_Pickups/Blueprint_Pickup_Parent.Blueprint_Pickup_Parent_C:OnItemSpawnedBySpawnComponent",
        function(Context, ...)
            local actor = Context:get()
            local level = actor:GetLevel()
            local world = actor:GetWorld()
            local outer = actor:GetOuter()
            ConsoleLog("=== Pickup identity ===")
            ConsoleLog("Actor: " .. actor:GetFullName())
            ConsoleLog("Class: " .. actor:GetClass():GetFullName())

            local itemData = actor:GetPropertyValue("InventoryItemData")
            if itemData ~= nil then
                ConsoleLog("Item data: " .. itemData:GetFullName())
            end

            ConsoleLog("=== Actor hierarchy ===")
            ConsoleLog("Actor: " .. actor:GetFullName())

            if level ~= nil then
                ConsoleLog("Level: " .. level:GetFullName())
            end

            if world ~= nil then
                ConsoleLog("World: " .. world:GetFullName())
            end

            if outer ~= nil then
                ConsoleLog("Outer: " .. outer:GetFullName())
                local outer2 = outer:GetOuter()
                if outer2 ~= nil then
                    ConsoleLog("Outer's outer: " .. outer2:GetFullName())
                end
            end

            ConsoleLog("Actor: " .. actor:GetFullName())
            ConsoleLog("Level: " .. tostring(level))
            ConsoleLog("World: " .. tostring(world))
            local original = actor:GetPropertyValue("InventoryItemData")

            ConsoleLog("Before: " .. original:GetFullName())

            local dummyItemData = StaticFindObject(
                "/Game/Assets/Inventory/ItemData/Collectables/Collectable_DoomJazzWine.Collectable_DoomJazzWine"
            )

            ConsoleLog("Dummy found: " .. tostring(dummyItemData))

            if dummyItemData ~= nil then
                actor:SetPropertyValue("InventoryItemData", dummyItemData)

                local updated = actor:GetPropertyValue("InventoryItemData")
                ConsoleLog("After: " .. updated:GetFullName())
            end

        end

        
    )
    print("Spawn hook IDs: " .. tostring(spawnPreID) .. ", " .. tostring(spawnPostID))
end)