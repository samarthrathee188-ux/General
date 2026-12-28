// Every shot on paper. One table, one candle; which page lies on it is in the four files below. The shot's number (rows_books.py) says which picture it is.
import {SHOTS as A} from "/film/books_table.js";
import {SHOTS as B} from "/film/books_quarrel.js";
import {SHOTS as C} from "/film/books_bones.js";
import {SHOTS as D} from "/film/books_men.js";
import {SHOTS as E} from "/film/books_pages.js";
import {SHOTS as F} from "/film/books_out.js";
const S={...F,...E,...A,...B,...C,...D};
export const make=(env,b,J)=>{const n=b.shot;const f=S[n]||S[n.replace(/[a-z]$/,"")];if(!f)throw new Error("books: no shot "+n);return f(env,b,J);};
