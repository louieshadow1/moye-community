-- Moye Gallery integration test. The supplied upstream modules run against memory.
-- Copyright (c) 2026 louieshadow1
-- SPDX-License-Identifier: LicenseRef-MITNC-1.0
local files, source, legacy = ...
local root = "/test/settings"
local inbox = root .. "/simpleui/sui_presets/sui_presets_import"
local prefix = "simpleui_hs_"
local state = {
    simpleui_layout = {pages = {{id=1, modules={"quote"}}}},
    simpleui_hs_book_close_target = "book_folder",
    simpleui_hs_quote_enabled = true,
    simpleui_hs_bento_width_currently = 67,
    simpleui_hide_label_clock = false,
    simpleui_style_wallpaper = "saved.png",
    simpleui_style_wallpaper_enabled = true,
    simpleui_tab_grid_instances = {"tab_grid_one", "tab_grid_two"},
    second_screen = {pages = {{modules = {"tab_grid_two"}}}},
    simpleui_bar_tabs = {"history", "home"},
}
local function copy(value)
    if type(value) ~= "table" then return value end
    local result = {}
    for k, v in pairs(value) do result[k] = copy(v) end
    return result
end
local function noop() end
local function get(_, k) return state[k] end
local function put(_, k, v) state[k] = v end
local loaded = package.loaded
loaded["infra/sui_store"] = {
    readSetting=get, get=get, saveSetting=put, set=put, setNoFlush=put,
    delNoFlush=put, flush=noop, iterateKeys=function() return pairs(state) end,
    nilOrTrue=function(_, k) return state[k] ~= false end,
    isTrue=function(_, k) return state[k] == true end,
}
G_reader_settings = {readSetting=function(_, key)
    if legacy and key:match("^simpleui_bento_width_") then return 50 end
end}
loaded.datastorage = {getSettingsDir=function() return root end}
loaded["libs/libkoreader-lfs"] = {
    attributes=function() return "directory" end,
    dir=function(path)
        assert(path == inbox)
        local entries = {"README.md", "icons_sui_icn.lua", "moye_sui_hs (1).lua", "a_sui_hs.lua.txt"}
        for name in pairs(files) do entries[#entries+1] = name end
        local n = 0
        return function() n = n + 1; return entries[n] end
    end,
}
loaded["infra/sui_custom_screens"] = {list=function() return {{layout_key="second_screen"}} end}
loaded["modules/sui_moduleregistry"] = {
    getInstanceKeys=function() return {"simpleui_tab_grid_instances"} end, invalidate=noop,
}
loaded.util = {tableDeepCopy=copy}
loaded.logger = {warn=noop, dbg=noop}
loaded["infra/sui_i18n"] = {translate=function(s) return s end}
loaded["infra/sui_paths"] = {getPluginDir=function() return "/test/simpleui/" end}
loaded["infra/sui_memory"] = {budgets=function() return {} end}
loaded["infra/sui_lru"] = {new=function() return {} end}
for _, dep in ipairs({"dump", "ffi/util", "ffi/blitbuffer", "infra/sui_core", "infra/sui_fonts",
                      "infra/sui_text", "infra/sui_backdrop", "infra/sui_cover_cache", "ui/uimanager"}) do
    loaded[dep] = {}
end

local function loadModule(name)
    loaded[name] = assert(loadstring(source[name], "@" .. name))()
    return loaded[name]
end
-- LuaSettings can read only the reviewed files supplied by the test runner.
dofile = function(path)
    local name = path:sub(#inbox+2)
    assert(path == inbox .. "/" .. name and files[name])
    return setfenv(assert(loadstring(files[name], "@" .. name)), {})()
end
loadModule("luasettings")
local bento = loadModule("infra/sui_bento")
local config = loadModule("infra/sui_config")
local layout = loadModule("infra/sui_layout")
local presets = loadModule("features/sui_presets")
local cases = {
    {"moye_liubai_sui_hs.lua", "留白", "currently"},
    {"moye_cangshu_sui_hs.lua", "藏书", "flat_library"},
    {"moye_rihe_sui_hs.lua", "日和", "clock,currently"},
    {"moye_sui_hs.lua", "书房", "currently,new_books"},
}
local function original()
    assert(state.simpleui_layout.pages[1].modules[1] == "quote" and state.simpleui_hs_quote_enabled)
    assert(state.simpleui_hs_book_close_target == "book_folder")
    assert(state.simpleui_hs_bento_width_currently == 67 and state.simpleui_hide_label_clock == false)
    assert(state.second_screen.pages[1].modules[1] == "tab_grid_two")
    assert(table.concat(state.simpleui_bar_tabs, ",") == "history,home")
    assert(state.simpleui_style_wallpaper_enabled and state.simpleui_style_wallpaper == "saved.png")
    assert(table.concat(state.simpleui_tab_grid_instances, ",") == "tab_grid_one,tab_grid_two")
    assert(state.simpleui_hs_flat_library_grid_cols == nil and state.simpleui_hs_currently_enabled == nil)
end
local choices = presets.listImportFiles()
assert(#choices == #cases)
local discovered = {}
for _, choice in ipairs(choices) do discovered[choice.name] = choice.path end
assert(presets.save("before"))
for _, spec in ipairs(cases) do
    local file, name = spec[1], "墨页 · " .. spec[2]
    local path = assert(discovered[file])
    assert(presets.import(path) == name)
    assert(presets.import(path) == name .. " (1)")
    original()
end

local function switch(spec, suffix)
    local name = "墨页 · " .. spec[2] .. suffix
    assert(presets.apply(name))
    local pages = layout.load().pages
    local page = pages[1]
    assert(#pages == 1 and page.id == 1 and table.concat(page.modules, ",") == spec[3])
    local rows, spans = layout.pageRows(page, prefix)
    local old_split = legacy and spec[2] == "书房"
    assert(#rows == (old_split and 1 or #page.modules), name)
    for _, id in ipairs(page.modules) do
        assert(state[prefix .. id .. "_enabled"] == true)
        assert(spans[id] == (old_split and 3 or bento.FULL), id)
        if spec[2] ~= "书房" then assert(state["simpleui_hide_label_" .. id]) end
    end
    assert(state.simpleui_hs_coverdeck_enabled == false)
    assert(state.simpleui_hs_book_close_target == "homescreen")
    assert(state.simpleui_style_wallpaper == nil and state.simpleui_style_wallpaper_enabled == nil)
    assert(table.concat(state.simpleui_tab_grid_instances) == "tab_grid_two")
    assert(state.second_screen.pages[1].modules[1] == "tab_grid_two")
    assert(table.concat(state.simpleui_bar_tabs, ",") == "history,home")
    if spec[2] == "藏书" then
        assert(state.simpleui_hs_flat_library_grid_rows == 2 and state.simpleui_hs_flat_library_grid_cols == 4)
        assert(state.simpleui_hs_flat_library_sort_mode == "title_asc")
        assert(state.simpleui_hs_flat_library_progress_style == "none")
        assert(not state.simpleui_hs_currently_enabled and not state.simpleui_hs_clock_enabled)
    else
        assert(state.simpleui_hs_currently_show_title and state.simpleui_hs_currently_show_progress)
        assert(state.simpleui_hs_currently_bar_style == "with_pct")
        assert(state.simpleui_hs_flat_library_grid_rows == nil)
        if spec[2] == "日和" then
            assert(state.simpleui_hs_clock_style == "digital" and state.simpleui_hs_clock_date)
            assert(state.simpleui_hs_clock_date_format == "iso" and not state.simpleui_hs_clock_battery)
            assert(not state.simpleui_hs_currently_show_author and config.getThumbScalePct("currently", prefix) == 90)
        elseif spec[2] == "留白" then
            assert(state.simpleui_hs_currently_show_author and config.getThumbScalePct("currently", prefix) == 140)
            assert(not state.simpleui_hs_clock_enabled and not state.simpleui_hs_new_books_enabled)
        else
            assert(state.simpleui_hs_new_books_grid_cols == 4)
        end
    end
    -- Modifying the live page must leave the imported copy unchanged.
    page.modules[1] = "changed"
    assert(presets.getAll()[name].simpleui_layout.pages[1].modules[1] ~= "changed")
end
for _, first in ipairs(cases) do
    for _, next_theme in ipairs(cases) do
        switch(first, "")
        switch(next_theme, " (1)")
        assert(presets.apply("before"))
        original()
    end
end
for _, spec in ipairs(cases) do
    local name = "墨页 · " .. spec[2]
    presets.delete(name .. " (1)")
    assert(presets.exists(name) and not presets.exists(name .. " (1)"))
end
original()
