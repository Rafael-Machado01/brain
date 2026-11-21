<?php

use Illuminate\Support\Facades\Route;
use App\Http\Controllers\AuthController;
use App\Http\Controllers\MainController;
use App\Http\Middleware\CheckIsLogged;
use App\Http\Middleware\CheckIsNotLogged;

Route::middleware([CheckIsNotLogged::class])->group(function() {
    Route::get('/login',[AuthController::class, 'login']);
    Route::post('/loginSubmit', [AuthController::class,'loginSubmit']);
});


Route::middleware([CheckIsLogged::class])->group(function () {
    Route::get('/logout', [AuthController::class, 'logout'])->name("logout");
    Route::get('/', [MainController::class, 'index'])->name("home");
    Route::get("/edit/{id}", [MainController::class, 'editNote'])->name("edit");
    Route::get("/delete/{id}", [MainController::class, 'deleteNote'])->name("delete");
    Route::post("/newNoteSubmit", [MainController::class, 'newNoteSubmit'])->name("newNoteSubmit");
    Route::get("/editNote/{id}", [MainController::class, 'editNote'])->name("editNote");
    Route::post("/editNoteSubmit/", [MainController::class, 'editNoteSubmit'])->name("editNoteSubmit");
    Route::get("/deleteNote/{id}", [MainController::class,"deleteNote"]->name("deleteNote"));
    Route::get("/deleteNoteConfirm", [MainController::class,"deleteNoteConfirm"]->name("deleteNoteConfirm"));


    Route::get('/newNote', [MainController::class, 'newNote'])->name("new");
});
