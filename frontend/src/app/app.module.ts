import { NgModule } from '@angular/core';
import { BrowserModule } from '@angular/platform-browser';
import { FormsModule } from '@angular/forms';
import { HttpClientModule } from '@angular/common/http'; // <-- KROK 1: Dodaj ten import

import { AppComponent } from './app.component';

@NgModule({
  declarations: [
    AppComponent
  ],
  imports: [
    BrowserModule,
    FormsModule,
    HttpClientModule // <-- KROK 2: Dodaj to do tablicy imports
  ],
  providers: [],
  bootstrap: [AppComponent]
})
export class AppModule { }